// =================================================================== INFINITE DUNGEON - Day 21 v2 (26 Dec 2026): the gold egg hatches two days early. Minus is free.
// mnHat (0..1 the shell bursts: gold and glass shards fly)  inBrk (0..1 the glass dome is gone)  mnA (0..1 Minus, hatched)  mnBob (0..1 he hovers over the incubator)
// mnU (0..1 he flies through the gold cave, over the dragon, out)  mnFly (0..1 wings spread)  mnG (0..1 at the gate: out of the doors, a loop, to the wall next to Zero; 1 = perched)
// mnGrin (0..1 his grin)  mnPuff (0..1 a puff of fire from his mouth)  mnF (facing, +1 / -1)
const MN21 = { c: [[-57.4, -2.3, 1.45], [-52.0, -1.6, 5.5], [-45.0, -3.3, 6.0], [-36.5, -4.4, 7.5]], g: [[0, 2.7, 1.2], [1.6, 7.2, 4.0], [2.4, 4.0, 8.6], [0.95, 1.75, 6.95]] };
function bez3(Q, u) { const v = 1 - u; return [0, 1, 2].map(i => v * v * v * Q[0][i] + 3 * v * v * u * Q[1][i] + 3 * v * u * u * Q[2][i] + u * u * u * Q[3][i]); }

function dgMinus21(P, o) {                                                                   // Minus: a red dragon body, wings and tail; a green goblin head, big ears, two horns
  const ev = clamp(o.ev || 0, 0, 1.4), evs = (o.ev || 0) > 0, t = o.t || 0, a = clamp(o.a ?? 1), k = (o.k || 1) * (1 + 1.7 * ev), f = o.f || 1, fly = clamp(o.fly || 0), grin = clamp(o.grin ?? 1), pop = o.pop ?? 1; if (a <= 0.01) return;
  const c = ip(P[0], P[1], P[2]), s = IS * k * pop, lw = 0.045;
  ctx.save(); ctx.globalAlpha *= a * (1 - 0.92 * clamp(o.inv || 0)); ctx.translate(c[0], c[1]); ctx.scale(s * f, s); ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.strokeStyle = DGINK; ctx.lineWidth = lw;
  const fl = fly > 0.01 ? Math.sin(t * 16) : 0, bob = 0.03 * Math.sin(t * 5);
  ctx.translate(0, bob);
  const shape = (pts, fill) => { ctx.beginPath(); pts.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.closePath(); ctx.fillStyle = fill; ctx.fill(); ctx.stroke(); };
  // the wings, behind: folded on the back when perched, spread and beating when he flies
  for (const side of [-1, 1]) {
    const sp = lerp(0.25, 1, fly) * (1 + 0.35 * fl * side * 0 + 0.3 * fl), wx = -0.05 + side * 0.02, wy = -0.62, L = 0.62 * lerp(0.6, 1.25, fly) * (evs ? 1.3 : 1);
    const an = (side < 0 ? -2.35 : -0.75) + (side < 0 ? -1 : 1) * 0.0 - side * (1 - sp) * 0.9 * (side < 0 ? -1 : 1);
    const tip = [wx + Math.cos(an) * L, wy + Math.sin(an) * L - 0.25 * fl * fly], m1 = [wx + Math.cos(an + side * 0.5) * L * 0.8, wy + Math.sin(an + side * 0.5) * L * 0.8 + 0.15], m2 = [wx + Math.cos(an + side * 0.95) * L * 0.55, wy + Math.sin(an + side * 0.95) * L * 0.55 + 0.22];
    ctx.beginPath(); ctx.moveTo(wx, wy); ctx.lineTo(tip[0], tip[1]); ctx.quadraticCurveTo(lerp(tip[0], m1[0], 0.5), lerp(tip[1], m1[1], 0.5) + 0.08, m1[0], m1[1]); ctx.quadraticCurveTo(lerp(m1[0], m2[0], 0.5), lerp(m1[1], m2[1], 0.5) + 0.07, m2[0], m2[1]); ctx.quadraticCurveTo(wx, wy + 0.25, wx, wy + 0.12); ctx.closePath();
    ctx.fillStyle = evs ? (side < 0 ? '#c2400e' : '#ff7a1e') : side < 0 ? '#8e1f22' : '#b8322a'; ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(wx, wy); ctx.lineTo(m1[0], m1[1]); ctx.moveTo(wx, wy); ctx.lineTo(m2[0], m2[1]); ctx.lineWidth = lw * 0.7; ctx.stroke(); ctx.lineWidth = lw;
  }
  // the tail with its spade
  ctx.beginPath(); ctx.moveTo(-0.14, -0.2); ctx.quadraticCurveTo(-0.55, -0.05, -0.62, -0.38 + 0.06 * Math.sin(t * 4)); ctx.lineWidth = 0.13; ctx.strokeStyle = DGINK; ctx.stroke(); ctx.lineWidth = 0.08; ctx.strokeStyle = '#d0402e'; ctx.stroke(); ctx.lineWidth = lw; ctx.strokeStyle = DGINK;
  const tq = [-0.62, -0.38 + 0.06 * Math.sin(t * 4)]; shape([[tq[0], tq[1] - 0.12], [tq[0] + 0.09, tq[1] + 0.02], [tq[0] - 0.09, tq[1] + 0.03]], '#d0402e');
  // legs (tucked when flying)
  for (const lx of [-0.09, 0.09]) { const fy = fly * 0.12; ctx.beginPath(); ctx.moveTo(lx, -0.18); ctx.lineTo(lx + 0.02, -0.02 - fy); ctx.lineWidth = 0.11; ctx.stroke(); ctx.lineWidth = 0.065; ctx.strokeStyle = '#c23a2a'; ctx.stroke(); ctx.lineWidth = lw; ctx.strokeStyle = DGINK;
    ctx.beginPath(); ctx.ellipse(lx + 0.05, -0.02 - fy, 0.07, 0.035, 0, 0, 7); ctx.fillStyle = '#e8c070'; ctx.fill(); ctx.stroke(); }
  // the body: red scales, a cream belly
  ctx.beginPath(); ctx.ellipse(0, -0.36, 0.2, 0.25, 0, 0, 7); ctx.fillStyle = '#d0402e'; ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.ellipse(0.05, -0.33, 0.11, 0.18, 0, 0, 7); ctx.fillStyle = '#f2d08a'; ctx.fill();
  for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(-0.03, -0.45 + i * 0.09); ctx.quadraticCurveTo(0.05, -0.42 + i * 0.09, 0.13, -0.45 + i * 0.09); ctx.lineWidth = lw * 0.5; ctx.strokeStyle = 'rgba(140,70,30,0.7)'; ctx.stroke(); }
  ctx.lineWidth = lw; ctx.strokeStyle = DGINK;
  const mk = clamp(o.mark || 0); if (mk > 0.01) { ctx.save(); ctx.globalAlpha *= mk; ctx.fillStyle = evs ? '#fff6c8' : '#ff2030'; ctx.beginPath(); ctx.arc(0.05, -0.4, 0.035, 0, 7); ctx.fill(); ctx.beginPath(); ctx.moveTo(0.03, -0.39); ctx.lineTo(0.07, -0.39); ctx.lineTo(0.08, -0.3); ctx.lineTo(0.02, -0.3); ctx.closePath(); ctx.fill(); ctx.restore(); }   // the clue: a red keyhole on his belly
  // goblin arms
  for (const [ax, sg] of [[-0.17, -1], [0.17, 1]]) { const up = fly * 0.15; ctx.beginPath(); ctx.moveTo(ax, -0.46); ctx.lineTo(ax + sg * 0.1, -0.33 - up); ctx.lineWidth = 0.09; ctx.stroke(); ctx.lineWidth = 0.05; ctx.strokeStyle = '#78b83e'; ctx.stroke(); ctx.lineWidth = lw; ctx.strokeStyle = DGINK;
    ctx.beginPath(); ctx.arc(ax + sg * 0.1, -0.32 - up, 0.04, 0, 7); ctx.fillStyle = '#78b83e'; ctx.fill(); ctx.stroke(); }
  // the goblin head
  ctx.save(); ctx.translate(0.03, -0.78);
  shape([[-0.16, -0.02], [-0.52, -0.2 - 0.04 * Math.sin(t * 3)], [-0.14, 0.1]], '#78b83e'); shape([[0.18, -0.02], [0.5, -0.22 + 0.04 * Math.sin(t * 3 + 1)], [0.16, 0.1]], '#78b83e');   // big ears
  ctx.beginPath(); ctx.moveTo(-0.3, -0.13); ctx.lineTo(-0.2, -0.05); ctx.moveTo(0.3, -0.14); ctx.lineTo(0.21, -0.05); ctx.strokeStyle = 'rgba(40,80,20,0.6)'; ctx.stroke(); ctx.strokeStyle = DGINK;
  if (evs) { for (const sg of [-1, 1]) { shape([[sg * 0.06 + 0.02, -0.16], [sg * 0.2 + 0.02, -0.36], [sg * 0.17 + 0.02, -0.56], [sg * 0.33 + 0.02, -0.34], [sg * 0.15 + 0.02, -0.12]], '#ffd24a'); } shape([[-0.03, -0.18], [0.02, -0.38], [0.07, -0.18]], '#ffd24a'); } else { shape([[-0.08, -0.17], [-0.15, -0.36], [-0.01, -0.2]], '#f2e2b0'); shape([[0.07, -0.18], [0.12, -0.37], [0.13, -0.17]], '#f2e2b0'); }                         // two dragon horns
  ctx.beginPath(); ctx.ellipse(0, 0, 0.2, 0.18, 0, 0, 7); ctx.fillStyle = '#86c84a'; ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.ellipse(0.12, 0.05, 0.08, 0.06, 0, 0, 7); ctx.fillStyle = '#6aa832'; ctx.fill();                                                           // snout
  for (const ex of [-0.07, 0.09]) { ctx.beginPath(); ctx.ellipse(ex, -0.03, 0.055, 0.06, 0, 0, 7); ctx.fillStyle = '#fff2a0'; ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.ellipse(ex + 0.015, -0.025, 0.018, 0.04, 0, 0, 7); ctx.fillStyle = '#c01818'; ctx.fill(); }
  ctx.beginPath(); ctx.moveTo(-0.08, 0.09); ctx.quadraticCurveTo(0.03, 0.09 + 0.08 * grin, 0.16, 0.08); ctx.strokeStyle = DGINK; ctx.lineWidth = lw * 0.9; ctx.stroke();
  if (grin > 0.3) shape([[0.09, 0.095], [0.11, 0.145], [0.125, 0.09]], '#ffffff');                                                                            // one fang
  ctx.restore();
  if ((o.book || 0) > 0.01 && typeof dgMinusBook22 === 'function') dgMinusBook22(o, t, lw);                                    // Day 22: the book in his hands
  ctx.restore();
  const eye = ip(P[0], P[1], P[2]), ec = [eye[0] + f * 0.04 * s, eye[1] - 0.81 * s + bob * s];
  const fx_ = (fn) => (o.clip ? dgEmitC(o.clip, fn) : (o.direct ? fn() : dgEmit(fn))); if (evs) { const W_ = (x, y) => [eye[0] + f * x * s, eye[1] + (y + bob) * s]; fx_(() => { for (const [x, y, z_, n_] of [[-0.42, -1.02, 0.3, 8], [0.5, -1.05, 0.3, 8], [-0.3, -0.72, 0.22, 6], [0.03, -1.12, 0.2, 7], [-0.62, -0.42, 0.16, 6]]) fire24(W_(x, y), s * z_, t, 2751 + Math.round(x * 90), '255,240,160', '255,90,20', n_, a); glow16(W_(0.05, -0.4), s * 0.14, '255,230,140', 0.3 * a); glow16(W_(0, -0.5), s * 1.3, '255,110,40', 0.16 * a); }); if (!o.direct) dgLight(W_(0, -0.6), IS * k * 3.0, [255, 190, 130], 0.32 * a); } fx_(() => { glow16(ec, s * 0.4, '255,200,80', 0.35 * a * (1 - clamp(o.inv || 0)) * (o.fxk ?? 1)); if (typeof dgMinusFx22 === 'function') dgMinusFx22(o, t, ec, s, f, a); if (mk > 0.01) glow16([ec[0] + f * 0.02 * s, ec[1] + 0.45 * s], s * 0.25, '255,20,40', mk);
    const pf = clamp(o.puff || 0); if (pf > 0.01) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 7; i++) { const ph = clamp(pf * 1.3 - i * 0.04), x = ec[0] + f * s * (0.25 + ph * 0.9), y = ec[1] + s * 0.08 + (hash(i, 77) - 0.5) * s * 0.4 * ph;
      ctx.beginPath(); ctx.arc(x, y, s * (0.07 + 0.16 * ph), 0, 7); ctx.fillStyle = `rgba(255,${150 + 80 * hash(i, 9)},40,${0.7 * (1 - ph) * Math.sin(PI * pf)})`; ctx.fill(); } ctx.restore(); } });
}

function dgHatchFx21(t, clipS) {                                                            // the burst: shards of gold shell and glass, a ring of light
  const h = clamp(sv('mnHat', 0)); if (h <= 0.005 || h >= 0.999) return;
  const E = ip(INC[0], INC[1], DGDC.zf + 1.4);
  dgEmitC(clipS, () => { ctx.save();
    const fl = Math.max(0, 1 - h * 3); if (fl > 0) glow16(E, IS * (3 + 6 * h), '255,230,150', fl);
    ctx.beginPath(); ctx.ellipse(E[0], E[1], IS * 7 * h, IS * 3 * h, 0, 0, 7); ctx.strokeStyle = `rgba(255,220,140,${0.8 * (1 - h)})`; ctx.lineWidth = Math.max(1, IS * 0.25 * (1 - h)); ctx.stroke();
    for (let i = 0; i < 22; i++) { const an = hash(i, 31) * 2 * PI, sp = 2 + 4 * hash(i, 32), glass = i % 3 === 0, x = E[0] + Math.cos(an) * sp * IS * h, y = E[1] + Math.sin(an) * sp * IS * 0.6 * h - IS * 3 * h + IS * 7 * h * h, r = IS * (glass ? 0.22 : 0.3) * (0.6 + hash(i, 33));
      ctx.save(); ctx.translate(x, y); ctx.rotate(an + t * 8 + i); ctx.beginPath(); ctx.moveTo(-r, -r * 0.4); ctx.lineTo(r * 0.8, -r * 0.6); ctx.lineTo(r * 0.3, r * 0.7); ctx.closePath();
      ctx.globalAlpha = 1 - h * h; ctx.fillStyle = glass ? 'rgba(190,240,255,0.7)' : '#f0c040'; ctx.fill(); ctx.strokeStyle = glass ? 'rgba(255,255,255,0.9)' : DGINK; ctx.lineWidth = Math.max(0.5, IS * 0.03); ctx.stroke(); ctx.restore(); }
    ctx.restore(); });
  dgLight(E, IS * 12 * (1 - h), [255, 220, 150], 1, [clipS]);
}

function dgMinusCave21(t, clipS) {                                                          // Minus in the gold cave: hovering over the incubator, then flying out over the dragon
  dgHatchFx21(t, clipS);
  const a = clamp(sv('mnA', 0)); if (a <= 0.01 || sv('mnOut', 0) > 0.5) return;                      // mnOut (Day 23): he is not in the cave (mnA is also the Minotaur's)
  const u = clamp(sv('mnU', 0)), fly = clamp(sv('mnFly', 0)), z = DGDC.zf, Q = bez3(MN21.c, u), du = bez3(MN21.c, clamp(u + 0.02));
  const P = [Q[0], Q[1], z + Q[2] + 0.15 * Math.sin(t * 4) * clamp(sv('mnBob', 0))];
  if (sv('mnFree', 0) > 0.5) { P[0] = sv('mnPx', Q[0]); P[1] = sv('mnPy', Q[1]); P[2] = z + sv('mnPz', Q[2]) + 0.15 * Math.sin(t * 4) * clamp(sv('mnBob', 0)); }      // Day 22: anywhere in the cave
  const pop = 0.6 + 0.4 * eOut3(clamp(a * 1.4)) + 0.08 * Math.sin(PI * clamp(a * 1.4));
  const sx = ip(du[0], du[1], z + du[2])[0] - ip(Q[0], Q[1], z + Q[2])[0], f = u > 0.005 && u < 0.995 ? (sx >= 0 ? 1 : -1) : (sv('mnF', 1) >= 0 ? 1 : -1);
  dgMinus21(P, { t, a, k: 1.5, f, fly, grin: sv('mnGrin', 1), pop, puff: sv('mnPuff', 0), mark: sv('mnKey', 0), clip: clipS, inv: sv('mnInv', 0), book: sv('bkH', 0), bookOpen: sv('bkHO', 0), cast: sv('mnCast', 0) });
  dgLight(ip(P[0], P[1], P[2] + 0.8), IS * 4, [255, 170, 80], 0.5 * a * (1 - clamp(sv('mnInv', 0))), [clipS]);
}

function dgTopMinus21(t) {                                                                  // at the gate: out of the doors, a loop over the avenue, then up to the wall, next to Zero (Day 22: mnQ = anywhere, gate frame)
  const g = clamp(sv('mnG', 0)), a = clamp(sv('mnA', 0)), free = sv('mnQ', 0) > 0.5; if (a <= 0.01 || (g <= 0.001 && !free)) return [];
  const Q = free ? [sv('mnQx', 0.95), sv('mnQy', 1.75), sv('mnQz', 6.95) + 0.12 * Math.sin(t * 4) * clamp(sv('mnBob', 0))] : bez3(MN21.g, g), Qn = free ? Q : bez3(MN21.g, clamp(g + 0.02)), P = gtW(Q[0], Q[1], Q[2]), Pn = gtW(Qn[0], Qn[1], Qn[2]);
  const perched = !free && g >= 0.999, f = perched || free ? (sv('mnF', -1) >= 0 ? 1 : -1) : ((ip(...Pn)[0] - ip(...P)[0]) >= 0 ? 1 : -1);
  return [{ k: gtK(Q[1]) + (perched ? 0.02 : 3), fn: () => dgMinus21(P, { t, a, k: 1.25, f, fly: free ? sv('mnFly', 1) : (perched ? 0 : 1), grin: sv('mnGrin', 1), puff: sv('mnPuff', 0), mark: sv('mnKey', 0), clip: null, inv: sv('mnInv', 0), book: sv('bkH', 0), bookOpen: sv('bkHO', 0), cast: sv('mnCast', 0) }) }];
}
