
// =================================================================== INFINITE DUNGEON - Day 15 (13 Dec 2026): the acid trap, under the dungeon
// Vote of Day 14: Instagram @max_piet1 (46 likes): "I'm finally first so my plan is still the portal trap but simpler instead they teleport over a pool of acid under the dungeon
//   it has a trap door so can also be opened manually".
// The cavern (DGAC): dug under the Heart room. A basin of acid between two stone ledges, a stone bridge across it with a trap door in the middle, a portal in the ceiling
//   right above the trap door (whoever steps into the portal at the gate falls out of this one), and in the Heart room above, a lever that opens the trap door.
// ST keys: acB (0..1: 0..0.4 dig, 0.4..0.7 the acid rises, 0.7..1 the bridge, the trap door, the portal)  acTrap (0 shut .. 1 open)  acPort (0..1 the portal glows)  acFlash (0..1 a flash in it)
//   acAcid / acProp (0..1, optional: the level of the acid and the bridge + trap door + portal, set apart from acB; Day 15 builds the trap door before the acid)  acTorch (0..1 the three standing torches; default: lit once dug)
//   acSpl (0..1 a splash in the acid, under the trap door)  acFizz (0..1 more bubbles and vapour)  acDw (0..1 three undead smiths dig, on the ledges)
//   dmA (0..1 the straw dummy)  dmH (its height above the trap door)  dmDrop (0..1 it falls through the open trap door, sinks and melts)
//   (the portal hangs 5.3 m over the trap door: higher, it would hide behind the front of the cut)
//   asA (0..1 the stranger, in the cavern)  asH (his height above the trap door)  asHands (0..1)
//   lvOn (1 = the lever in the Heart room)  lvPull (0..1 pulled)  lvGlow (0..1 its red knob glows)
//   gtPortal (0..1 the portal in the doorway of the gate, at the surface)  gtPFlash (0..1 a flash in it)  (drawn by dungeon_gate.js)
const DGAC = { x0: -59.4, x1: -45.2, y0: -6.6, zf: DGHR.zf - 11.2, zc: DGHR.zf - 1.9, px0: -57.0, px1: -47.6 }; DGAC.zb = DGAC.zf - 2.8; DGAC.zl = DGAC.zf - 0.7;
const ACB = { y0: -3.95, y1: -2.35, t0: -53.5, t1: -51.1 };                                     // the bridge (in y) and the trap door (in x)
const ACP = [(ACB.t0 + ACB.t1) / 2, (ACB.y0 + ACB.y1) / 2];                                       // the spot under the portal, on the trap door
const ACLV = [-50.8, -0.95];                                                                      // the lever, on the floor of the Heart room
function dgAcidClip() { const A = DGAC, ah = 1.8, m = (A.x0 + A.x1) / 2, w = (A.x1 - A.x0) / 2, top = A.zc - ah, pts = [[A.x0, 0, A.zf], [A.px0, 0, A.zf], [A.px0, 0, A.zb], [A.px1, 0, A.zb], [A.px1, 0, A.zf], [A.x1, 0, A.zf], [A.x1, 0, top]];
  for (let k = 1; k < 12; k++) { const a = k / 12 * PI; pts.push([m + Math.cos(a) * w, 0, top + Math.sin(a) * ah]); } pts.push([A.x0, 0, top]); return pts; }
function acLevel(f) { const A = DGAC; return lerp(A.zb + 0.05, A.zl, fgE3(clamp(f))); }
const ACTQ = [[-58.6, -5.8, 0], [-58.9, -1.0, 0], [-46.6, -0.7, 1]];                              // standing torches: x, y, 1 = on the right ledge (drawn after the bridge)

// ---------------------------------------------------------------- the straw dummy (the test)
function dgDummy15(P, o) {
  const a = clamp(o.a ?? 1), t = o.t || 0, sw = o.sw || 0; if (a <= 0.01) return;
  dgIn(P, 1, 1, () => { ctx.globalAlpha = a; ctx.rotate(sw);
    ctx.fillStyle = '#5a3a22'; ctx.fillRect(-0.06, -1.1, 0.12, 1.1); ctx.fillRect(-0.32, -0.08, 0.64, 0.08);
    ctx.beginPath(); ctx.roundRect(-0.6, -1.42, 1.2, 0.09, 0.04); dgBlobF('#6a4428', 0.02);
    for (const s of [-1, 1]) for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.moveTo(s * 0.6, -1.37); ctx.lineTo(s * (0.72 + 0.05 * Math.sin(i * 2.1)), -1.47 + i * 0.05); ctx.strokeStyle = '#e8c45a'; ctx.lineWidth = 0.025; ctx.stroke(); }
    ctx.beginPath(); ctx.ellipse(0, -1.12, 0.3, 0.38, 0, 0, 2 * PI); dgBlobF('#c9a26a');
    for (const y of [-1.36, -0.84]) { ctx.beginPath(); ctx.moveTo(-0.24, y); ctx.lineTo(0.24, y); ctx.strokeStyle = '#7a5a30'; ctx.lineWidth = 0.035; ctx.stroke(); }
    for (const [r, c] of [[0.13, '#d8313a'], [0.085, '#f2e6c8'], [0.04, '#d8313a']]) { ctx.beginPath(); ctx.arc(0.02, -1.12, r, 0, 7); ctx.fillStyle = c; ctx.fill(); }
    ctx.beginPath(); ctx.arc(0, -1.72, 0.22, 0, 7); dgBlobF('#d4ae76');
    ctx.strokeStyle = '#3a2814'; ctx.lineWidth = 0.025; for (const ex of [-0.08, 0.08]) { ctx.beginPath(); ctx.moveTo(ex - 0.04, -1.78); ctx.lineTo(ex + 0.04, -1.7); ctx.moveTo(ex + 0.04, -1.78); ctx.lineTo(ex - 0.04, -1.7); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(-0.08, -1.62); ctx.quadraticCurveTo(0, -1.57, 0.08, -1.62); ctx.stroke();
    for (let i = 0; i < 7; i++) { ctx.beginPath(); ctx.moveTo(-0.12 + i * 0.04, -1.92); ctx.lineTo(-0.16 + i * 0.055, -2.02 - 0.03 * Math.sin(i * 1.7)); ctx.strokeStyle = '#e8c45a'; ctx.lineWidth = 0.022; ctx.stroke(); }
  });
}

// ---------------------------------------------------------------- the lever, in the Heart room (dgActors hook)
function dgActorsQ(zone, t, clipS) {
  const out = []; if (zone !== 'hrt' || sv('lvOn', 0) < 0.5) return out; const [x, y] = ACLV, z = DGHR.zf, pl = eInOut3(clamp(sv('lvPull', 0))), gl = clamp(sv('lvGlow', 0));
  out.push({ k: x + y, fn: () => { const lw = Math.max(0.3, IS * 0.022);
    ibox(x - 0.36, y - 0.28, z, x + 0.36, y + 0.28, z + 0.34, [62, 60, 72], { lw }); ibox(x - 0.26, y - 0.06, z + 0.34, x + 0.26, y + 0.06, z + 0.37, [20, 18, 26], { lw: lw * 0.6 });
    for (let i = 0; i < 4; i++) { const q = ip(x + 0.42, y + 0.1, z + 0.28 - i * 0.12); ctx.beginPath(); ctx.ellipse(q[0], q[1], IS * 0.05, IS * 0.07, 0.3 * (i % 2 ? 1 : -1), 0, 7); ctx.strokeStyle = '#8a8e9c'; ctx.lineWidth = Math.max(0.5, IS * 0.025); ctx.stroke(); }
    const an = lerp(-0.62, 0.62, pl) + clamp(sv('lvShake', 0)) * 0.07 * Math.sin(t * 41) * (0.6 + 0.4 * Math.sin(t * 7.3)), L = 1.05, p0 = ip(x, y, z + 0.36), p1 = ip(x + Math.sin(an) * L, y, z + 0.36 + Math.cos(an) * L);
    line([p0, p1], DGINK, Math.max(1.4, IS * 0.13)); line([p0, p1], '#7a7e8c', Math.max(0.8, IS * 0.08));
    isph([x + Math.sin(an) * L, y, z + 0.36 + Math.cos(an) * L], 0.17, [210, 40, 52], { lw });
    if (gl > 0.01) { dgEmitC(clipS, () => glow16(p1, IS * 0.7, '255,60,70', 0.7 * gl)); dgLight(p1, IS * 2.4, [255, 60, 70], 0.5 * gl, [clipS]); }
    if (typeof dgLock16 === 'function') dgLock16(x, y, z, an, L, t, clipS); } });
  return out;
}

// ---------------------------------------------------------------- the cavern
function dgAcidRoom(t) {
  const b = clamp(sv('acB', 0)); if (b <= 0.001) return;
  const A = DGAC, clipW = dgAcidClip(), clipS = dgScreen(clipW), dig = clamp(b / 0.4), prop = clamp(sv('acProp', clamp((b - 0.7) / 0.3))), lw = Math.max(0.4, IS * 0.022), acid = clamp(sv('acAcid', clamp((b - 0.4) / 0.3))), zA = acLevel(acid), tq = clamp(sv('acTorch', dig));
  const trap = clamp(sv('acTrap', 0)), port = clamp(sv('acPort', prop)) * prop, fl = clamp(sv('acFlash', 0)), spl = clamp(sv('acSpl', 0)), fz = clamp(sv('acFizz', 0)), cx = (A.px0 + A.px1) / 2;
  ctx.save(); ipath(clipS); ctx.clip();
  if (dig < 0.999) { const c = ip(cx, -2.5, A.zf + 1.5), R = IS * 13 * fgE3(dig) + 2; ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.clip(); }
  ctx.fillStyle = '#0c0a10'; ctx.fillRect(0, 0, vw, vh);
  dgPY(A.y0, () => { dgRaw(A.x0, A.x1, A.zb, A.zc, 9501); ctx.fillStyle = 'rgba(132,124,158,0.34)'; ctx.fillRect(A.x0, A.zb, A.x1 - A.x0, A.zc - A.zb); const g = ctx.createLinearGradient(0, A.zf + 2.5, 0, A.zc); g.addColorStop(0, 'rgba(4,8,6,0)'); g.addColorStop(1, 'rgba(4,8,6,0.55)'); ctx.fillStyle = g; ctx.fillRect(A.x0, A.zf + 2.5, A.x1 - A.x0, A.zc - A.zf - 2.5);
    if (acid > 0.01) { ctx.fillStyle = `rgba(90,255,60,${0.1 * acid})`; ctx.fillRect(A.px0, A.zf - 0.2, A.px1 - A.px0, 2.2); } });
  dgPX(A.x0, () => { dgRaw(A.y0, 0, A.zf, A.zc, 9511); ctx.fillStyle = 'rgba(120,112,146,0.28)'; ctx.fillRect(A.y0, A.zf, -A.y0, A.zc - A.zf); });
  dgPX(A.px0, () => { dgBricks(A.y0, 0, A.zb, A.zf, 0.8, 0.4, 9521, [96, 104, 96], 0.7); });
  dgPZ(A.zb, () => { ctx.fillStyle = '#24222c'; ctx.fillRect(A.px0, A.y0, A.px1 - A.px0, -A.y0); for (let j = 0, y = A.y0; y < -0.05; j++, y += 1.1) for (let i = 0, x = A.px0 - (j % 2) * 0.55; x < A.px1; i++, x += 1.1) { const a0 = Math.max(x, A.px0), c0 = Math.min(x + 1.1, A.px1); if (c0 - a0 < 0.1) continue; ctx.fillStyle = rgbk([86, 92, 90], 0.7 + 0.25 * hash(i * 29 + j, 9611)); ctx.fillRect(a0 + 0.04, y + 0.04, c0 - a0 - 0.08, 1.02); } });
  dgPZ(A.zf, () => { for (const [u0, u1] of [[A.x0, A.px0], [A.px1, A.x1]]) { ctx.fillStyle = '#25222c'; ctx.fillRect(u0, A.y0, u1 - u0, -A.y0);
    for (let j = 0, y = A.y0; y < -0.05; j++, y += 0.8) for (let i = 0, x = u0 - (j % 2) * 0.4; x < u1; i++, x += 0.8) { const a = Math.max(x, u0), c = Math.min(x + 0.8, u1); if (c - a < 0.1) continue; ctx.fillStyle = rgbk([104, 100, 116], 0.78 + 0.25 * hash(i * 31 + j, 9531)); ctx.fillRect(a + 0.03, y + 0.03, c - a - 0.06, 0.74); } } });
  const dwf = clamp(sv('acDw', 0)), dwarf = (x, y, f, o) => { if (dwf <= 0.01) return; const ph = (t * 1.3 + o) % 1, sw = ph < 0.55 ? ph / 0.55 * 0.5 : 0.5 + (ph - 0.55) / 0.45 * 0.5;       // the undead smiths dig
    const e = dgDwarfU([x, y, A.zf], { f, sw, a: dwf, k: 1.05, ham: 1 }); if (e) dgEmitC(clipS, () => glow16(e, IS * 0.45, '120,255,140', 0.8 * dwf));
    if (ph < 0.14) { const hp = ip(x + f * 0.62, y - 0.05, A.zf + 0.35), u = ph / 0.14; dgEmitC(clipS, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let j = 0; j < 9; j++) { const an = -PI / 2 + (hash(j + o * 50, 9601) - 0.5) * 2.2, r = IS * (0.3 + 1.0 * u) * (0.6 + 0.5 * hash(j, 9602));
      ctx.beginPath(); ctx.arc(hp[0] + Math.cos(an) * r, hp[1] + Math.sin(an) * r + IS * 0.6 * u * u, Math.max(0.6, IS * 0.04), 0, 7); ctx.fillStyle = `rgba(255,${190 + 50 * hash(j, 9603) | 0},120,${1 - u})`; ctx.fill(); } ctx.restore(); }); dgLight(hp, IS * 2.2, [255, 170, 90], 0.7 * (1 - u), [clipS]); } };
  const torch = side => { if (tq <= 0.01) return; ACTQ.forEach(([x, y, sd], i) => { if (sd !== side) return; dgTorch13([x, y, A.zf], tq, t, 20 + i); const c = ip(x, y, A.zf + 1.75); dgLight(c, IS * 6.5, [255, 178, 96], 0.95 * tq, [clipS]); dgEmitC(clipS, () => glow16(c, IS * 0.9, '255,180,90', 0.4 * tq)); }); };
  torch(0); dwarf(A.x0 + 1.25, -2.2, 1, 0); dwarf(A.x0 + 1.5, -4.6, 1, 0.45);
  if (typeof dgAcid16 === 'function') dgAcid16(t, clipS, 'back');
  const body = (who, P, under) => { if (who === 'dm') dgDummy15(P, { a: sv('dmA', 1), t, sw: 0.25 * clamp(sv('dmDrop', 0) * 3) * Math.sin(t * 9) }); else if (who === 'zr') dgZero(P, { t, f: sv('azF', 1), fear: sv('azFear', 0), mouth: Math.round(sv('azMouth', 0)), look: sv('azLook', 0), looky: sv('azLookY', 0), ears: 1, glow: 1, pop: clamp(sv('azA', 1)), sham: 1, staff: 1, eyeV: 1, clip: clipS }); else dgStranger14(P, { t, a: sv('asA', 1), hands: sv('asHands', 0) }); };
  const bodies = [];                                                                              // [who, x, y, z]
  if (sv('dmA', 0) > 0.01) { const dr = clamp(sv('dmDrop', 0)), z = dr > 0 ? lerp(A.zf, zA - 2.4, dr * dr) : A.zf + Math.max(0, sv('dmH', 0)); bodies.push(['dm', ACP[0], ACP[1], z]); }
  if (sv('asA', 0) > 0.01) bodies.push(['as', ACP[0], ACP[1], A.zf + Math.max(0, sv('asH', 0))]);
  if (sv('azA', 0) > 0.01) bodies.push(['zr', ACP[0] + 0.1, ACP[1], A.zf + Math.max(0, sv('azH', 0))]);
  for (const [w, x, y, z] of bodies) if (z + 2.1 < zA) body(w, [x, y, z]);                         // all under: the acid covers them
  if (acid > 0.01) {                                                                              // the acid
    const S = [ip(A.px0, A.y0, zA), ip(A.px1, A.y0, zA), ip(A.px1, 0, zA), ip(A.px0, 0, zA)], g = ctx.createLinearGradient(S[0][0], S[0][1], S[2][0], S[2][1]);
    g.addColorStop(0, 'rgba(70,200,40,0.94)'); g.addColorStop(0.5, 'rgba(120,255,60,0.94)'); g.addColorStop(1, 'rgba(60,180,40,0.94)'); ipath(S); ctx.fillStyle = g; ctx.fill();
    ctx.save(); ipath(S); ctx.clip(); ctx.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 9; i++) { const y = A.y0 + (-A.y0) * hash(i, 9541), x0 = A.px0 + (A.px1 - A.px0) * ((hash(i, 9542) + t * 0.05 * (0.5 + hash(i, 9543))) % 1), q0 = ip(x0, y, zA), q1 = ip(x0 + 1.4, y, zA); line([q0, q1], 'rgba(220,255,170,0.35)', Math.max(0.6, IS * 0.05)); }
    const nb = Math.round(26 + 40 * fz); for (let i = 0; i < nb; i++) { const u = (t * (0.8 + 0.6 * hash(i, 9551)) + hash(i, 9552)) % 1, x = A.px0 + 0.3 + (A.px1 - A.px0 - 0.6) * hash(i, 9553), y = A.y0 + 0.3 + (-A.y0 - 0.6) * hash(i, 9554), q = ip(x, y, zA), r = IS * (0.05 + 0.13 * hash(i, 9555)) * (0.4 + u);
      ctx.beginPath(); ctx.arc(q[0], q[1] - r * 0.3, r, 0, 7); ctx.strokeStyle = `rgba(230,255,190,${0.75 * (1 - u)})`; ctx.lineWidth = Math.max(0.5, IS * 0.02); ctx.stroke(); }
    ctx.restore();
    if (spl > 0.01) { const c = ip(ACP[0], ACP[1], zA); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.beginPath(); ctx.ellipse(c[0], c[1], IS * (0.4 + 2.8 * spl), IS * (0.2 + 1.4 * spl), 0, 0, 7); ctx.strokeStyle = `rgba(200,255,140,${0.9 * (1 - spl)})`; ctx.lineWidth = IS * 0.12; ctx.stroke(); ctx.restore();
      for (let i = 0; i < 22; i++) { const an = 2 * PI * hash(i, 9561), sp = 1.2 + 2.0 * hash(i, 9562), up = 2.5 + 2.5 * hash(i, 9563), u = spl * 1.4, q = ip(ACP[0] + Math.cos(an) * sp * u, ACP[1] + Math.sin(an) * sp * u * 0.6, zA + up * u - 5.5 * u * u); if (q[1] > ip(0, 0, zA)[1] + 9999) continue;
        ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(0.8, IS * (0.06 + 0.06 * hash(i, 9564))), 0, 7); ctx.fillStyle = `rgba(150,255,90,${0.95 * (1 - spl)})`; ctx.fill(); } }
  }
  for (const [w, x, y, z] of bodies) if (z + 2.1 >= zA && z < A.zf - 0.05) { const L0 = ip(x - 4, y, zA), L1 = ip(x + 4, y, zA); ctx.save(); ctx.beginPath(); ctx.moveTo(L0[0], L0[1]); ctx.lineTo(L1[0], L1[1]); ctx.lineTo(L1[0], -9999); ctx.lineTo(L0[0], -9999); ctx.closePath(); ctx.clip(); body(w, [x, y, z]); ctx.restore(); }   // half in the acid, or falling through the trap door
  if (prop > 0.01) { const e = fgE3(prop), z1 = A.zf, z0 = A.zf - 0.45, col = [112, 108, 124];                                                                   // the bridge and the trap door
    ctx.save(); ctx.globalAlpha = e; ibox(A.px0 - 0.3, ACB.y0, z0, ACB.t0, ACB.y1, z1, col, { lw });
    const an = eInOut3(trap) * PI * 0.47, w = (ACB.t1 - ACB.t0) / 2;
    for (const s of [-1, 1]) { const hx = s < 0 ? ACB.t0 : ACB.t1, ex = hx - s * w * Math.cos(an), ez = z1 - w * Math.sin(an);
      const Q = [ip(hx, ACB.y0, z1), ip(ex, ACB.y0, ez), ip(ex, ACB.y1, ez), ip(hx, ACB.y1, z1)]; ipath(Q); ctx.fillStyle = rgbk([92, 66, 44], s < 0 ? 0.95 : 0.85); ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = lw * 1.2; ctx.stroke();
      for (const v of [0.25, 0.75]) { const a0 = ip(lerp(hx, ex, 0), lerp(ACB.y0, ACB.y1, v), z1), a1 = ip(ex, lerp(ACB.y0, ACB.y1, v), ez); line([a0, a1], '#2c2e38', Math.max(0.8, IS * 0.06)); } }
    if (trap < 0.05) { const c0 = ip(ACP[0], ACB.y0, z1), c1 = ip(ACP[0], ACB.y1, z1); line([c0, c1], 'rgba(20,10,8,0.8)', Math.max(0.6, IS * 0.03)); }
    ibox(ACB.t1, ACB.y0, z0, A.px1 + 0.3, ACB.y1, z1, col, { lw }); ctx.restore(); }
  for (const [w, x, y, z] of bodies) if (z >= A.zf - 0.05) body(w, [x, y, z]);                      // on the trap door, or falling out of the portal
  torch(1); dwarf(A.x1 - 1.5, -0.9, -1, 0.7);
  if (port > 0.01) { const zp = A.zf + 5.3, c = ip(ACP[0], ACP[1], zp), rx = IS * 1.4 * C30 * 1.15, ry = rx * 0.5, f2 = fl;                                     // the portal in the ceiling
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], rx * 1.3); g.addColorStop(0, `rgba(190,120,255,${0.65 * port})`); g.addColorStop(1, 'rgba(110,40,220,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(c[0], c[1], rx * 1.3, ry * 1.3, 0, 0, 7); ctx.fill();
    for (let k = 0; k < 5; k++) { const r = 1 - k * 0.17, ph = t * (2.2 + k * 0.5) * (k % 2 ? -1 : 1); ctx.beginPath(); ctx.ellipse(c[0], c[1], rx * r, ry * r, 0, ph, ph + 4.2); ctx.strokeStyle = `rgba(${200 - k * 12},${130 + k * 20},255,${0.8 * port})`; ctx.lineWidth = Math.max(1, IS * (0.1 - k * 0.012)); ctx.stroke(); }
    if (f2 > 0.01) { const gf = ctx.createRadialGradient(c[0], c[1], 0, c[0], c[1], rx * 1.12); gf.addColorStop(0, `rgba(250,240,255,${0.95 * f2})`); gf.addColorStop(0.6, `rgba(225,190,255,${0.7 * f2})`); gf.addColorStop(1, 'rgba(190,120,255,0)'); ctx.fillStyle = gf; ctx.beginPath(); ctx.ellipse(c[0], c[1], rx * 1.12, ry * 1.12, 0, 0, 7); ctx.fill(); }
    ctx.restore(); dgLight(c, IS * 6, [170, 90, 255], 0.7 * port + 0.8 * f2, [clipS]); }
  if (acid > 0.01) { for (let i = 0; i < Math.round(10 + 16 * fz); i++) { const u = (t * 0.25 * (0.6 + 0.6 * hash(i, 9571)) + hash(i, 9572)) % 1, x = A.px0 + (A.px1 - A.px0) * hash(i, 9573), y = A.y0 + 0.4 + (-A.y0 - 0.8) * hash(i, 9574), q = ip(x + 0.4 * Math.sin(u * 5 + i), y, zA + 0.3 + 3.2 * u);   // vapour
      ctx.beginPath(); ctx.ellipse(q[0], q[1], IS * (0.35 + 0.6 * u), IS * (0.22 + 0.35 * u), 0, 0, 7); ctx.fillStyle = `rgba(140,255,110,${(0.1 + 0.12 * fz) * Math.sin(u * PI) * acid})`; ctx.fill(); } }
  if (dig < 0.999) for (let i = 0; i < 30; i++) { const u = (t * 0.6 + hash(i, 9581)) % 1, q = ip(A.x0 + (A.x1 - A.x0) * hash(i, 9582), A.y0 * hash(i, 9583), A.zf + 0.4 + 4 * hash(i, 9584) + 1.2 * u); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.06 + 0.1 * u), 0, 7); ctx.fillStyle = `rgba(180,170,160,${0.35 * (1 - u)})`; ctx.fill(); }
  dgPY(0, () => {                                                                                  // the cut: the basin seen in section, the acid in it
    ctx.fillStyle = '#4a4a56'; ctx.fillRect(A.px0, A.zb, 0.3, A.zf - A.zb); ctx.fillRect(A.px1 - 0.3, A.zb, 0.3, A.zf - A.zb); ctx.fillRect(A.px0, A.zb, A.px1 - A.px0, 0.3);
    if (acid > 0.01) { const g = ctx.createLinearGradient(0, A.zb, 0, zA); g.addColorStop(0, 'rgba(20,90,20,0.98)'); g.addColorStop(1, 'rgba(110,240,60,0.98)'); ctx.fillStyle = g; ctx.fillRect(A.px0 + 0.3, A.zb + 0.3, A.px1 - A.px0 - 0.6, zA - A.zb - 0.3);
      for (let i = 0; i < 18; i++) { const u = (t * (0.4 + 0.4 * hash(i, 9591)) + hash(i, 9592)) % 1, x = A.px0 + 0.5 + (A.px1 - A.px0 - 1) * hash(i, 9593), z = A.zb + 0.4 + (zA - A.zb - 0.6) * u; if (z > zA - 0.1) continue; ctx.beginPath(); ctx.arc(x, z, 0.05 + 0.08 * hash(i, 9594), 0, 7); ctx.strokeStyle = 'rgba(210,255,170,0.6)'; ctx.lineWidth = 0.025; ctx.stroke(); } } });
  ctx.restore();
  if (dig > 0.05) dgLight(ip(cx, -2.5, A.zf + 2.5), IS * 10, [200, 180, 150], (acid > 0.5 ? 0.25 : 0.55) * dig, [clipS]);
  if (acid > 0.01) for (const x of [A.px0 + 1.5, cx, A.px1 - 1.5]) dgLight(ip(x, -2.5, zA + 0.8), IS * 7.5, [90, 255, 70], (0.6 + 0.3 * fz) * acid, [clipS]);
  if (acid > 0.01) dgEmitC(clipS, () => glow16(ip(cx, -1.5, zA), IS * 4, '120,255,80', 0.22 * acid));
  ipath(clipS); ctx.strokeStyle = 'rgba(8,8,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.lineJoin = 'round'; ctx.stroke();
  if (typeof dgAcid16 === 'function') dgAcid16(t, clipS, 'fx');
}
