// =================================================================== INFINITE DUNGEON \u00b7 Day 12 (9 Dec 2026): "The Reopening", a short drama
// Votes of Day 11: TikTok Andri: "Make an interesting cup chandelier design and a new coffee station PLSSS!"; Instagram @jacopo.dm12 (18 likes): hatch the egg, Zero king of the spirits.
// The caf\u00e9 reopens at night under a chandelier made of cups, with a new copper coffee station. Preston (the ex's new boyfriend, Day 9) spills his coffee on the hero;
// the manager texts the owner (ZERO HOLDINGS), the hero answers under the table: "Never heard of him." Preston is thrown out. That night, the ex searches "ZERO HOLDINGS LLC owner".
// ST keys \u00b7 caf\u00e9 (set9 'cafe'): night12 (0/1 the reopening night) ch12 (0..1 the chandelier of cups is built, ring by ring) chL12 (0..1 its bulbs light up)
//   cs12 (0..1 the new copper coffee station replaces the old machine) ban12 (0..1 the GRAND REOPENING banner and string lights) crowd12 (0..1)
//   spill12 (0..1 coffee flies from spillA to spillB, slow motion) spillA spillB ([x, y, z]) \u00b7 spot12 ([x, y, z]) spotA12 (0..1 the room goes dark around it) \u00b7 mood12 (0..1 a cold blue grade)
//   city: cafeSign11 'reopen' (GRAND REOPENING TONIGHT) \u00b7 set9 'exroom' (her bedroom, at night)
//   phone overlays: mail12 (0..1 the email from ZERO HOLDINGS) mailT12 (0..1 typed) mailSend12 (0..1) \u00b7 sms12 (0..1 the manager's text, then his reply) smsT12 (0..1 typed) smsSend12
//     search12 (0..1 her search) srT12 (0..1 typed) srRes12 (0..1 "1 result") \u00b7 fz12 (0..1 the freeze-frame grade, for the character cards)
// people: o.stain (0..1 a coffee stain on the hoodie) \u00b7 o.pour (0..1 the cup tips over)
const MAIL12 = ['Close the caf\u00e9 today.', 'Hang a chandelier made of cups.', 'Install a new coffee station.', 'Reopen tonight.', '', 'One rule: treat every customer', "like he's the owner."];
function cafe12Under(t) {                                                                    // on the walls, before the furniture
  const bn = clamp(sv('ban12', 0)); if (bn > 0.01) { ctx.save(); ctx.globalAlpha = bn;
    wText('y', 5.6, 0.03, 3.55, 'GRAND REOPENING', 0.3, '#ffe9a8', '#7a1e2a', '#ffd43b');
    for (let i = 0; i < 26; i++) { const x = 0.3 + i * 0.37, z = 3.25 - 0.18 * Math.sin((i % 9) / 8 * PI), p = ip(x, 0.03, z), on = 0.6 + 0.4 * Math.sin(t * 3 + i * 1.3); ctx.beginPath(); ctx.arc(p[0], p[1], Math.max(1, IS * 0.045), 0, 7); ctx.fillStyle = `rgba(255,${(200 + 40 * on) | 0},120,${0.6 + 0.4 * on})`; ctx.fill(); }
    ctx.restore(); }
}
function cafe12Station(t) {                                                                  // the new copper coffee station, on the counter (instead of the old machine)
  const c = clamp(sv('cs12', 0)); if (c <= 0.01) return false; const e = eOutBack(c, 1.4), z0 = 1.1;
  ibox(2.02, 1.05, z0, 2.78, 2.6, z0 + 0.72 * e, [196, 116, 64], { lw: 0.6 }); ibox(2.0, 1.03, z0 + 0.72 * e, 2.8, 2.62, z0 + 0.8 * e, [150, 84, 46], { lw: 0.5 });
  for (let i = 0; i < 3; i++) { const y = 1.35 + i * 0.45; ibox(2.78, y - 0.08, z0 + 0.25, 2.92, y + 0.08, z0 + 0.34, [70, 60, 56], { lw: 0.3 }); const p = ip(2.8, y, z0 + 0.5 * e); ctx.beginPath(); ctx.arc(p[0], p[1], Math.max(1, IS * 0.07), 0, 7); ctx.fillStyle = '#f6efe0'; ctx.fill(); ctx.strokeStyle = '#3a2a20'; ctx.lineWidth = Math.max(0.4, IS * 0.015); ctx.stroke(); }
  icyl(2.4, 1.2, z0 + 0.8 * e, 0.12, 0.38 * e, [160, 100, 60], { lw: 0.4 }); isph([2.4, 1.2, z0 + 1.2 * e], 0.13 * e, [210, 140, 80], { lw: 0.3 });       // the grinder's hopper
  if (c > 0.6) { ctx.save(); ctx.globalAlpha = clamp((c - 0.6) * 2.5); wText('x', 2.81, 1.82, z0 + 0.6, 'COFFEE STATION', 0.11, '#fff3d0', '#3a1e10', null, '800 PXpx Inter'); ctx.restore(); }
  return true;
}
function cafe12Chandelier(t) {                                                               // Andri's chandelier: a cone of coloured cups on saucers, each on its own cord from a brass canopy, a warm bulb inside every cup
  const b = clamp(sv('ch12', 0)); if (b <= 0.01) return; const L = clamp(sv('chL12', 1)), C = [5.0, 2.75], top = 4.6, N = 19;
  const COLS = [[246, 239, 226], [159, 216, 200], [244, 167, 185], [242, 196, 107], [143, 184, 232], [232, 139, 90]];
  const cups = []; for (let i = 0; i < N; i++) { const f = i / (N - 1), r = 0.85 - 0.68 * f, an = i * 2.39996 + 0.4; cups.push({ i, x: C[0] + Math.cos(an) * r, y: C[1] + Math.sin(an) * r, z: 3.45 - 0.75 * f, col: COLS[i % 6] }); }
  const lw = Math.max(0.4, IS * 0.011), k = IS * IRS * C30 * 1.155;
  cups.sort((p, q) => (p.x + p.y) - (q.x + q.y));
  for (const c of cups) {
    const u = clamp(b * 1.6 - c.i / N * 0.6); if (u <= 0) continue; const z = c.z + 0.5 * (1 - eOutBack(u, 1.3)), a = clamp(u * 3);
    const r0 = 0.062, r1 = 0.088, h = 0.1, rs = 0.13;
    const P0 = ip(c.x, c.y, z), P1 = ip(c.x, c.y, z + h), Q = ip(c.x, c.y, top);
    ctx.save(); ctx.globalAlpha = a;
    { const gc = ctx.createLinearGradient(0, Q[1], 0, P1[1]); gc.addColorStop(0, 'rgba(30,22,18,0)'); gc.addColorStop(0.5, 'rgba(30,22,18,0.55)'); gc.addColorStop(1, 'rgba(30,22,18,0.8)'); ctx.beginPath(); ctx.moveTo(Q[0], Q[1]); ctx.lineTo(P1[0], P1[1] - 0.02 * IS); ctx.strokeStyle = gc; ctx.lineWidth = Math.max(0.5, IS * 0.007); ctx.stroke(); }      // the cord
    ctx.beginPath(); ctx.ellipse(P0[0], P0[1] + 0.004 * IS, rs * k, rs * k * 0.577, 0, 0, 2 * PI); ctx.fillStyle = rgbk(c.col, 0.92); ctx.fill(); ctx.strokeStyle = 'rgba(8,10,16,0.75)'; ctx.lineWidth = lw; ctx.stroke();   // the saucer
    ctx.beginPath(); ctx.ellipse(P0[0], P0[1] - 0.008 * IS, rs * k * 0.55, rs * k * 0.32, 0, 0, 2 * PI); ctx.strokeStyle = rgbk(c.col, 0.6); ctx.lineWidth = lw * 0.8; ctx.stroke();
    const hx = P0[0] + r1 * k * 0.98, hy = (P0[1] + P1[1]) / 2;                                // the handle, on the right
    ctx.beginPath(); ctx.ellipse(hx, hy, 0.04 * k, 0.05 * k, 0, -PI / 2, PI / 2); ctx.strokeStyle = 'rgba(8,10,16,0.8)'; ctx.lineWidth = lw * 3.2; ctx.stroke(); ctx.strokeStyle = rgbk(c.col, 0.8); ctx.lineWidth = lw * 1.6; ctx.stroke();
    ctx.beginPath(); ctx.ellipse(P0[0], P0[1], r0 * k, r0 * k * 0.577, 0, 0, PI); ctx.lineTo(P1[0] - r1 * k, P1[1]); ctx.ellipse(P1[0], P1[1], r1 * k, r1 * k * 0.577, 0, PI, 0, true); ctx.closePath();   // the cup
    const g = ctx.createLinearGradient(P1[0] - r1 * k, 0, P1[0] + r1 * k, 0); g.addColorStop(0, rgbk(c.col, 1)); g.addColorStop(0.6, rgbk(c.col, 0.84)); g.addColorStop(1, rgbk(c.col, 0.62)); ctx.fillStyle = g; ctx.fill();
    ctx.strokeStyle = 'rgba(8,10,16,0.8)'; ctx.lineWidth = lw; ctx.stroke();
    ctx.beginPath(); ctx.ellipse(P1[0], P1[1] + 0.012 * IS, r1 * k * 0.98, r1 * k * 0.5, 0, PI * 0.05, PI * 0.95); ctx.strokeStyle = 'rgba(255,255,255,0.55)'; ctx.lineWidth = lw * 1.4; ctx.stroke();   // a gold rim line
    ctx.beginPath(); ctx.ellipse(P1[0], P1[1], r1 * k, r1 * k * 0.577, 0, 0, 2 * PI);              // the inside, lit by the bulb
    const fl = 0.85 + 0.15 * Math.sin(t * 5 + c.i * 1.7), gi = ctx.createRadialGradient(P1[0], P1[1] + 0.01 * IS, 0, P1[0], P1[1], r1 * k);
    if (L > 0.05) { gi.addColorStop(0, `rgba(255,250,215,${fl})`); gi.addColorStop(0.5, `rgba(255,205,120,${0.9 * fl})`); gi.addColorStop(1, rgbk(c.col, 0.55)); } else { gi.addColorStop(0, '#8a7a66'); gi.addColorStop(1, rgbk(c.col, 0.5)); }
    ctx.fillStyle = gi; ctx.fill(); ctx.strokeStyle = 'rgba(8,10,16,0.8)'; ctx.lineWidth = lw; ctx.stroke();
    ctx.restore();
    if (L > 0.05) wglow([c.x, c.y, z + h + 0.03], 0.22, '255,214,150', 0.22 * L * a);
  }
  if (L > 0.05) wglow([C[0], C[1], 2.7], 3.4, '255,206,140', 0.16 * L * b);
}
function cafe12Spill(t) {                                                                       // the coffee: a stream that arcs from Preston's cup onto the hoodie, then a splash
  const u = clamp(sv('spill12', 0)); if (u <= 0.001 || u >= 0.999 || !ST.spillA || !ST.spillB) return; const A = ST.spillA, B = ST.spillB;
  const Q = s => { const w = Math.sin(s * PI); return ip(lerp(A[0], B[0], s), lerp(A[1], B[1], s) + 0.04 * w, lerp(A[2], B[2], s) + 0.14 * w); };
  const hd = clamp(u * 1.7), tl = clamp(u * 1.7 - 0.6);
  if (hd > tl + 0.01) { const n = 18; ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    for (const [col, k] of [['#2a160a', 1.0], ['#6a3a1a', 0.62], ['rgba(255,226,190,0.55)', 0.16]]) { ctx.beginPath();
      for (let i = 0; i <= n; i++) { const p = Q(lerp(tl, hd, i / n)); if (i) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]); }
      ctx.strokeStyle = col; ctx.lineWidth = Math.max(1, IS * 0.05 * k * (1 - 0.4 * tl)); ctx.stroke(); }
    ctx.restore(); }
  for (let i = 0; i < 7; i++) { const s0 = clamp(hd - 0.08 - i * 0.07); if (s0 <= tl) continue; const p = Q(s0), o = (hash(i, 1301) - 0.5) * IS * 0.12, r = IS * (0.014 + 0.01 * (i % 3));
    ctx.beginPath(); ctx.arc(p[0] + o, p[1] - Math.abs(o) * 0.6, r, 0, 7); ctx.fillStyle = '#4a2812'; ctx.fill(); }
  const d = clamp((u - 0.58) / 0.42); if (d > 0) for (let i = 0; i < 12; i++) {                      // the splash on impact
    const an = i / 12 * 2 * PI + 0.3, sp = 0.22 + 0.2 * hash(i, 77), q = [B[0] + Math.cos(an) * sp * d * 0.6, B[1] + Math.sin(an) * sp * d * 0.6, B[2] + 0.35 * Math.sin(Math.min(1, d * 1.4) * PI) * (0.5 + hash(i, 91)) - 0.5 * d * d];
    const p = ip(...q), r = IS * (0.018 + 0.016 * hash(i, 5)) * (1 - 0.5 * d); ctx.save(); ctx.globalAlpha = 1 - d * d; ctx.beginPath(); ctx.ellipse(p[0], p[1], r * 1.2, r, an, 0, 7); ctx.fillStyle = '#4a2812'; ctx.fill(); ctx.restore(); }
}
function post12(t) {
  const sA = clamp(sv('spotA12', 0)), md = clamp(sv('mood12', 0)), fz = clamp(sv('fz12', 0)), ml = clamp(sv('mail12', 0)), sm = clamp(sv('sms12', 0)), sr = clamp(sv('search12', 0));
  if (sA + md + fz + ml + sm + sr <= 0.001) return;
  ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  if (md > 0.01) { ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(150,170,215,${0.55 * md})`; ctx.fillRect(0, 0, vw, vh); ctx.globalCompositeOperation = 'source-over'; }
  if (sA > 0.01 && ST.spot12) { const P = ST.spot12, c = ip(P[0], P[1], P[2]), g = ctx.createRadialGradient(c[0], c[1], IS * 0.8, c[0], c[1], IS * 3.2); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${0.62 * sA})`); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, vh); }
  if (fz > 0.01) { ctx.globalCompositeOperation = 'saturation'; ctx.fillStyle = `rgba(128,128,128,${0.75 * fz})`; ctx.fillRect(0, 0, vw, vh); ctx.globalCompositeOperation = 'source-over'; ctx.fillStyle = `rgba(10,10,20,${0.25 * fz})`; ctx.fillRect(0, 0, vw, vh); }
  const phone = (a, rot, fn) => { const y = lerp(vh + 420, vh * 0.45, eOutBack(clamp(a * 3.5), 1.2)); ctx.save(); ctx.translate(vw / 2, y); ctx.rotate(rot); ctx.beginPath(); ctx.roundRect(-160, -310, 320, 620, 40); ctx.fillStyle = '#14151b'; ctx.fill(); ctx.strokeStyle = '#000'; ctx.lineWidth = 5; ctx.stroke();
    ctx.beginPath(); ctx.roundRect(-144, -292, 288, 584, 28); ctx.fillStyle = '#f4f5f8'; ctx.fill(); ctx.save(); ctx.clip(); fn(); ctx.restore(); ctx.restore(); };
  ctx.textBaseline = 'middle';
  if (ml > 0.01) phone(ml, 0.03, () => { const T = clamp(sv('mailT12', 0)), S = clamp(sv('mailSend12', 0));
    ctx.fillStyle = '#e6e8ef'; ctx.fillRect(-144, -292, 288, 70); ctx.fillStyle = '#1a1c24'; ctx.textAlign = 'center'; ctx.font = '800 17px Inter'; ctx.fillText('New message', 0, -250);
    ctx.textAlign = 'left'; ctx.font = '700 12px Inter'; ctx.fillStyle = '#7a7e8a'; ctx.fillText('From:', -126, -200); ctx.fillText('To:', -126, -174); ctx.fillText('Subject:', -126, -148);
    ctx.fillStyle = '#1a1c24'; ctx.font = '800 13px Inter'; ctx.fillText('ZERO HOLDINGS LLC', -80, -200); ctx.fillText('Caf\u00e9 manager', -96, -174); ctx.fillText('Tonight', -66, -148);
    ctx.fillStyle = '#d8dbe4'; ctx.fillRect(-126, -130, 252, 1);
    const all = MAIL12.join('\n'), n = Math.round(all.length * T), shown = all.slice(0, n).split('\n'); ctx.font = '600 15px Inter'; ctx.fillStyle = '#1a1c24';
    shown.forEach((l, i) => ctx.fillText(l, -126, -100 + i * 26)); if (T < 1 && Math.sin(t * 12) > 0) { const l = shown[shown.length - 1] || ''; ctx.fillRect(-126 + ctx.measureText(l).width + 2, -100 + (shown.length - 1) * 26 - 9, 2, 18); }
    const k = 1 - 0.08 * Math.sin(S * PI); ctx.save(); ctx.translate(0, 220); ctx.scale(k, k); ctx.beginPath(); ctx.roundRect(-90, -28, 180, 56, 18); ctx.fillStyle = S > 0.5 ? '#1d9a3a' : '#2a6ad8'; ctx.fill(); ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.font = '400 26px Anton'; ctx.fillText(S > 0.5 ? 'SENT \u2713' : 'SEND', 0, 2); ctx.restore(); });
  if (sm > 0.01) phone(sm, -0.03, () => { const T = clamp(sv('smsT12', 0)), S = clamp(sv('smsSend12', 0)), A = clamp(sv('smsIn12', 1));
    ctx.fillStyle = '#e6e8ef'; ctx.fillRect(-144, -292, 288, 80); ctx.fillStyle = '#1a1c24'; ctx.textAlign = 'center'; ctx.font = '800 16px Inter'; ctx.fillText('Caf\u00e9 manager', 0, -246); ctx.font = '600 11px Inter'; ctx.fillStyle = '#7a7e8a'; ctx.fillText('to ZERO HOLDINGS LLC', 0, -226);
    ctx.textAlign = 'left'; if (A > 0.01) { ctx.globalAlpha = A; ctx.beginPath(); ctx.roundRect(-128, -180, 220, 74, 16); ctx.fillStyle = '#e2e4ea'; ctx.fill(); ctx.fillStyle = '#1a1c24'; ctx.font = '600 14px Inter'; ctx.fillText('A customer named Preston', -114, -158); ctx.fillText('says he knows you.', -114, -136); ctx.globalAlpha = 1; }
    const rep = 'Never heard of him.', n = Math.round(rep.length * T);
    if (S > 0.01) { ctx.globalAlpha = S; ctx.beginPath(); ctx.roundRect(-30, -80, 158, 44, 16); ctx.fillStyle = '#2a7af0'; ctx.fill(); ctx.fillStyle = '#fff'; ctx.font = '700 14px Inter'; ctx.fillText(rep, -18, -58); ctx.globalAlpha = 1; }
    ctx.beginPath(); ctx.roundRect(-128, 236, 256, 40, 20); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = '#c8ccd6'; ctx.lineWidth = 1.5; ctx.stroke(); ctx.fillStyle = '#1a1c24'; ctx.font = '600 14px Inter';
    if (S < 0.5) { const s = rep.slice(0, n); ctx.fillText(s, -114, 256); if (T < 1 && Math.sin(t * 12) > 0) ctx.fillRect(-114 + ctx.measureText(s).width + 2, 247, 2, 18); } });
  if (sr > 0.01) phone(sr, 0.02, () => { const T = clamp(sv('srT12', 0)), R = clamp(sv('srRes12', 0)), q = 'ZERO HOLDINGS LLC owner', n = Math.round(q.length * T);
    ctx.fillStyle = '#fff'; ctx.fillRect(-144, -292, 288, 584); ctx.textAlign = 'center'; ctx.font = '800 22px Inter'; ctx.fillStyle = '#3a6ad8'; ctx.fillText('Search', 0, -230);
    ctx.beginPath(); ctx.roundRect(-128, -196, 256, 44, 22); ctx.strokeStyle = '#c8ccd6'; ctx.lineWidth = 2; ctx.stroke(); ctx.textAlign = 'left'; ctx.fillStyle = '#1a1c24'; ctx.font = '600 14px Inter'; const s = q.slice(0, n); ctx.fillText(s, -110, -174);
    if (T < 1 && Math.sin(t * 12) > 0) ctx.fillRect(-110 + ctx.measureText(s).width + 2, -183, 2, 18);
    if (R > 0.01) { ctx.globalAlpha = R; ctx.fillStyle = '#7a7e8a'; ctx.font = '700 12px Inter'; ctx.fillText('1 result', -126, -124); ctx.beginPath(); ctx.roundRect(-128, -108, 256, 96, 12); ctx.fillStyle = '#f2f3f7'; ctx.fill();
      ctx.fillStyle = '#1a3a8a'; ctx.font = '800 15px Inter'; ctx.fillText('ZERO HOLDINGS LLC', -114, -84); ctx.fillStyle = '#5a5e6a'; ctx.font = '600 12px Inter'; ctx.fillText('Registered owner:', -114, -60);
      ctx.fillStyle = '#1a1c24'; for (let i = 0; i < 9; i++) ctx.fillRect(-4 + i * 12, -68, 9, 14); ctx.globalAlpha = 1; } });
  ctx.restore();
}
// ---------------------------------------------------------------- her bedroom, at night (the last scene)
function set12ExRoom(t) {
  wSlab(-0.4, -0.4, 6.6, 6.4, 0, 1.4, '#2a2430', [60, 50, 66]);
  wq([[0, 0, 0.08], [6, 0, 0.08], [6, 6, 0.08], [0, 6, 0.08]], '#6a5a74');
  ibox(-0.3, -0.3, 0, 6, 0, 3.2, [120, 96, 150], { lw: 0.6 }); ibox(-0.3, 0, 0, 0, 6, 3.2, [104, 84, 134], { lw: 0.6 });
  dgPY(0.01, () => { ctx.fillStyle = '#0e1430'; ctx.fillRect(3.4, 1.0, 1.8, 1.6); ctx.strokeStyle = '#d8c8e8'; ctx.lineWidth = 0.08; ctx.strokeRect(3.4, 1.0, 1.8, 1.6); ctx.fillRect(4.26, 1.0, 0.08, 1.6);
    for (let i = 0; i < 14; i++) { ctx.fillStyle = `rgba(255,${(200 + 40 * hash(i, 1311)) | 0},120,${0.5 + 0.4 * Math.sin(t * 2 + i)})`; ctx.fillRect(3.5 + 1.6 * hash(i, 1312), 1.1 + 0.9 * hash(i, 1313), 0.06, 0.06); } });
  for (let i = 0; i < 18; i++) { const x = 0.4 + i * 0.32, p = ip(x, 0.03, 2.75 - 0.12 * Math.sin(i * 0.7)); ctx.beginPath(); ctx.arc(p[0], p[1], Math.max(1, IS * 0.04), 0, 7); ctx.fillStyle = `rgba(255,180,220,${0.6 + 0.4 * Math.sin(t * 2.5 + i)})`; ctx.fill(); }
  const items = [];
  items.push({ k: 1.2 + 3.0, fn: () => { ibox(0.1, 1.6, 0, 2.3, 4.4, 0.5, [70, 50, 80], { lw: 0.5 }); ibox(0.15, 1.65, 0.5, 2.25, 4.35, 0.7, [236, 200, 220], { lw: 0.4 }); ibox(0.15, 1.65, 0.7, 0.6, 4.35, 0.95, [250, 240, 246], { lw: 0.4 }); ibox(0.0, 1.55, 0, 0.12, 4.45, 1.5, [90, 64, 100], { lw: 0.5 }); } });
  items.push({ k: 1.0 + 1.0, fn: () => { ibox(0.2, 0.6, 0, 0.9, 1.3, 0.6, [210, 190, 220], { lw: 0.4 }); icyl(0.55, 0.95, 0.6, 0.1, 0.35, [240, 220, 180], { lw: 0.3 }); wglow([0.55, 0.95, 1.1], 1.6, '255,200,150', 0.5); } });
  wActors(t, items); wDraw(items);
  ibox(0, 5.9, 0.08, 6, 6.1, 0.5, [120, 96, 150], { lw: 0.5 }); ibox(5.9, 0, 0.08, 6.1, 6.1, 0.5, [120, 96, 150], { lw: 0.5 });
}
