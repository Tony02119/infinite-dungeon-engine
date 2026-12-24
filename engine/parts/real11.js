// =================================================================== INFINITE DUNGEON \u00b7 Day 11 (7 Dec 2026): the bank, the caf\u00e9 across from campus, the contract, the portfolio
// Vote of Day 10: Instagram @xad_insta (43 likes): "Nothing start investing and watch your money grow while still being hidden".
// Sets (ST.set9): 'bank' (the city bank: marble, tellers, the advisor's desk, the vault door, the glass door) \u00b7 'cafe' (the caf\u00e9 across from campus, the morning after)
// ST keys \u00b7 bank: door11 (0..1 the glass door slides open) champ11 (0..1 champagne and two flutes on the desk) card11 (0..1 a black card on the desk)
//   vaultGem11 (0..1 the hidden clue: a small red crystal at the centre of the vault door) \u00b7 cafe: steam11 (0..1) sign11 (0..1 "UNDER NEW MANAGEMENT" on the counter)
//   city: cafeSign11 ('sale' | 'sold') the sign on the caf\u00e9's front
//   overlays: inv11 (0..1 the portfolio app: the phone comes up, the chart draws) invTap11 (0..1 the INVEST button is pressed) invDone11 (0..1 "INVESTED" toast)
//   deal11 (0..1 the sale contract slides up) dealSign11 (0..1 the signature) dealStamp11 (0..1 the SOLD stamp)
// The contract names the buyer ZERO HOLDINGS LLC (his name in the game): the buyer's real name is nowhere.
function wText(face, x, y, z, txt, sz, fg, bg, bd, font) {                                        // text on a wall: face 'y' (plane y = const) or 'x' (plane x = const)
  const p = ip(x, y, z), px = sz * IS; if (px < 2.5) return; ctx.save(); ctx.translate(p[0], p[1]); ctx.transform(C30, face === 'y' ? S30 : -S30, 0, 1, 0, 0);
  ctx.font = font ? font.replace('PX', px) : `400 ${px}px Anton`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; const w = ctx.measureText(txt).width;
  if (bg) { ctx.fillStyle = bg; ctx.fillRect(-w / 2 - px * 0.35, -px * 0.72, w + px * 0.7, px * 1.44); if (bd) { ctx.strokeStyle = bd; ctx.lineWidth = Math.max(0.6, px * 0.08); ctx.strokeRect(-w / 2 - px * 0.35, -px * 0.72, w + px * 0.7, px * 1.44); } }
  ctx.fillStyle = fg; ctx.fillText(txt, 0, px * 0.04); ctx.restore();
}
function wFlute(x, y, z) { const a = ip(x, y, z), b = ip(x, y, z + 0.16), c = ip(x, y, z + 0.34); line([a, b], 'rgba(230,240,250,0.9)', Math.max(0.4, IS * 0.015));
  ctx.beginPath(); ctx.moveTo(b[0] - IS * 0.04, c[1]); ctx.lineTo(b[0] + IS * 0.04, c[1]); ctx.lineTo(b[0] + IS * 0.025, b[1]); ctx.lineTo(b[0] - IS * 0.025, b[1]); ctx.closePath(); ctx.fillStyle = 'rgba(250,224,120,0.85)'; ctx.fill(); ctx.strokeStyle = 'rgba(40,40,50,0.6)'; ctx.lineWidth = Math.max(0.3, IS * 0.01); ctx.stroke(); }
// ---------------------------------------------------------------- the bank (afternoon): 0..12 x 0..9
function set11Bank(t) {
  wSlab(-0.4, -0.4, 14.5, 10.6, 0, 1.4, '#3a3c44', [70, 66, 62]);
  wq([[12.2, -0.4, 0.004], [14.5, -0.4, 0.004], [14.5, 10.6, 0.004], [12.2, 10.6, 0.004]], '#8c8a86'); wq([[-0.4, 9.2, 0.004], [12.2, 9.2, 0.004], [12.2, 10.6, 0.004], [-0.4, 10.6, 0.004]], '#8c8a86');
  for (let i = 0; i < 12; i++) for (let j = 0; j < 9; j++) wq([[i, j, 0.08], [i + 1, j, 0.08], [i + 1, j + 1, 0.08], [i, j + 1, 0.08]], (i + j) % 2 ? '#e6dfd0' : '#c9bfab');      // marble
  wq([[9.4, 6.8, 0.09], [11.6, 6.8, 0.09], [11.6, 8.9, 0.09], [9.4, 8.9, 0.09]], '#7a1e2a', 'rgba(200,160,80,0.8)');                                                   // the mat at the door
  ibox(-0.3, -0.3, 0, 12, 0, 4.6, [214, 202, 176], { lw: 0.6 }); ibox(-0.3, 0, 0, 0, 9, 4.6, [200, 188, 162], { lw: 0.6 });
  wWallY(0, 12, 0.01, 0.08, 0.9, '#8a7450'); wWallX(0.01, 0, 9, 0.08, 0.9, '#7a6646'); line([ip(0, 0.02, 0.9), ip(12, 0.02, 0.9)], '#c8a050', Math.max(0.6, IS * 0.04)); line([ip(0.02, 0, 0.9), ip(0.02, 9, 0.9)], '#c8a050', Math.max(0.6, IS * 0.04));
  for (const x of [1.2, 4.0, 8.0, 11.0]) ibox(x - 0.22, 0, 0, x + 0.22, 0.24, 4.6, [232, 224, 204], { lw: 0.5 });                                                       // pilasters
  wText('y', 6.0, 0.03, 3.55, 'CITY BANK', 0.62, '#c8a040', null, null);
  const vg = ip(0.03, 5.4, 2.3); dgPX(0.03, () => { const cy = 2.3, cu = 5.4; ctx.save(); ctx.translate(cu, cy); ctx.scale(-1, 1);                                     // the vault door on the left wall
    ctx.beginPath(); ctx.arc(0, 0, 1.75, 0, 7); ctx.fillStyle = '#6a6e78'; ctx.fill(); ctx.strokeStyle = 'rgba(20,20,26,0.9)'; ctx.lineWidth = 0.06; ctx.stroke();
    ctx.beginPath(); ctx.arc(0, 0, 1.5, 0, 7); const g = ctx.createRadialGradient(-0.4, 0.4, 0.1, 0, 0, 1.6); g.addColorStop(0, '#d6dae2'); g.addColorStop(1, '#8a909c'); ctx.fillStyle = g; ctx.fill(); ctx.stroke();
    for (let k = 0; k < 12; k++) { const a = k / 12 * 2 * PI; ctx.beginPath(); ctx.arc(Math.cos(a) * 1.62, Math.sin(a) * 1.62, 0.06, 0, 7); ctx.fillStyle = '#3a3c44'; ctx.fill(); }
    ctx.beginPath(); ctx.arc(0, 0, 0.9, 0, 7); ctx.strokeStyle = 'rgba(60,64,74,0.8)'; ctx.lineWidth = 0.05; ctx.stroke();
    const sp = t * 0.15; ctx.strokeStyle = '#4a4e58'; ctx.lineWidth = 0.1; ctx.lineCap = 'round'; for (let k = 0; k < 3; k++) { const a = sp + k / 3 * 2 * PI; ctx.beginPath(); ctx.moveTo(-Math.cos(a) * 0.75, -Math.sin(a) * 0.75); ctx.lineTo(Math.cos(a) * 0.75, Math.sin(a) * 0.75); ctx.stroke(); }
    ctx.beginPath(); ctx.arc(0, 0, 0.2, 0, 7); ctx.fillStyle = '#5a5e68'; ctx.fill(); ctx.restore(); });
  const gem = clamp(sv('vaultGem11', 0)); if (gem > 0.01) { ctx.save(); ctx.globalAlpha = gem; dgGemP([vg[0], vg[1]], IS * 0.16, '#e0283c'); ctx.restore(); wglow([0.1, 5.4, 2.3], 1.3, '255,40,60', 0.6 * gem); }
  const items = [];
  items.push({ k: 3.6 + 1.6, fn: () => { ibox(0.6, 1.3, 0, 6.6, 2.0, 1.1, [120, 84, 56], { lw: 0.6 }); ibox(0.55, 1.25, 1.1, 6.65, 2.05, 1.18, [226, 220, 208], { lw: 0.5 });          // the tellers' counter
    for (let x = 0.6; x <= 6.61; x += 2.0) ibox(x - 0.03, 1.55, 1.18, x + 0.03, 1.65, 2.4, [180, 150, 80], { lw: 0.3 });
    ctx.save(); ctx.globalAlpha = 0.35; wq([[0.6, 1.6, 1.18], [6.6, 1.6, 1.18], [6.6, 1.6, 2.4], [0.6, 1.6, 2.4]], '#cfe6f6'); ctx.restore(); line([ip(0.6, 1.6, 2.4), ip(6.6, 1.6, 2.4)], '#b8943a', Math.max(0.5, IS * 0.03));
    for (const x of [1.6, 3.6, 5.6]) wText('y', x, 1.62, 2.15, 'TELLER', 0.16, '#3a2a10', '#e8d8a8', null, '800 PXpx Inter'); } });
  for (const x of [1.0, 2.4, 3.8, 5.2]) items.push({ k: x + 3.3, fn: () => { icyl(x, 3.3, 0, 0.05, 0.95, [200, 170, 80], { lw: 0.3 }); isph([x, 3.3, 0.98], 0.07, [220, 190, 90], { lw: 0.2 }); if (x < 5) { const a = ip(x, 3.3, 0.86), b = ip(x + 1.4, 3.3, 0.86), m = ip(x + 0.7, 3.3, 0.66); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.quadraticCurveTo(m[0], m[1], b[0], b[1]); ctx.strokeStyle = '#a8283c'; ctx.lineWidth = Math.max(0.8, IS * 0.05); ctx.stroke(); } } });
  items.push({ k: 9.0 + 4.6 + 0.2, fn: () => { ibox(8.3, 3.5, 0, 9.7, 5.7, 0.74, [70, 44, 30], { lw: 0.6 }); ibox(8.25, 3.45, 0.74, 9.75, 5.75, 0.8, [92, 58, 38], { lw: 0.5 });              // the advisor's desk
    ibox(8.4, 3.7, 0.8, 8.5, 4.5, 1.4, [24, 24, 28], { lw: 0.4 }); wq([[8.51, 3.76, 0.86], [8.51, 4.44, 0.86], [8.51, 4.44, 1.34], [8.51, 3.76, 1.34]], '#2a4a6a');
    wq([[9.0, 4.8, 0.805], [9.5, 4.8, 0.805], [9.5, 5.45, 0.805], [9.0, 5.45, 0.805]], '#f2ecdc', 'rgba(60,40,20,0.5)');
    const c = clamp(sv('champ11', 0)); if (c > 0.01) { ctx.save(); ctx.globalAlpha = c; icyl(9.0, 3.9, 0.8, 0.12, 0.5, [30, 70, 40], { lw: 0.4 }); icyl(9.0, 3.9, 1.3, 0.05, 0.16, [200, 170, 80], { lw: 0.3 }); wFlute(9.25, 4.35, 0.8); wFlute(9.4, 4.1, 0.8); ctx.restore(); }
    const k = clamp(sv('card11', 0)); if (k > 0.01) { ctx.save(); ctx.globalAlpha = k; wq([[9.2, 3.65, 0.806], [9.55, 3.65, 0.806], [9.55, 3.88, 0.806], [9.2, 3.88, 0.806]], '#101014', '#c8a040', Math.max(0.4, IS * 0.015)); ctx.restore(); } } });
  items.push({ k: 7.4 + 4.6 - 0.05, fn: () => wChair(7.4, 4.6, 1, [40, 40, 48]) }); items.push({ k: 10.5 + 4.6 - 0.05, fn: () => wChair(10.5, 4.6, -1, [120, 40, 46]) });
  items.push({ k: 11.3 + 7.7, fn: () => { ibox(11.0, 7.4, 0, 11.6, 8.0, 1.3, [150, 120, 70], { lw: 0.4 }); for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) ibox(11.62, 7.46 + i * 0.18, 0.55 + j * 0.38, 11.66, 7.6 + i * 0.18, 0.85 + j * 0.38, [[40, 90, 160], [200, 170, 60], [60, 140, 90]][i], { lw: 0.2 }); } });
  items.push({ k: 0.7 + 8.3, fn: () => wPlant(0.7, 8.3, 0.08, 1.2) }); items.push({ k: 11.4 + 0.8, fn: () => wPlant(11.4, 0.8, 0.08, 1.1) });
  wActors(t, items); wDraw(items);
  const d = clamp(sv('door11', 0));                                                                                                                                    // the front wall, low, and the glass door
  ibox(0, 8.9, 0.08, 9.3, 9.1, 0.55, [214, 202, 176], { lw: 0.5 }); ibox(11.7, 8.9, 0.08, 12.0, 9.1, 0.55, [214, 202, 176], { lw: 0.5 }); ibox(11.9, 0, 0.08, 12.1, 8.9, 0.5, [214, 202, 176], { lw: 0.5 });
  for (const x of [9.3, 11.7]) ibox(x - 0.08, 8.92, 0.08, x + 0.08, 9.08, 3.0, [180, 150, 80], { lw: 0.4 }); ibox(9.22, 8.92, 3.0, 11.78, 9.08, 3.16, [180, 150, 80], { lw: 0.4 });
  ctx.save(); ctx.globalAlpha = 0.3; for (const [x0, x1] of [[9.4 - 1.1 * d, 10.5 - 1.1 * d], [10.5 + 1.1 * d, 11.6 + 1.1 * d]]) { const a = Math.max(9.4, x0), b = Math.min(11.6, x1); if (b - a > 0.02) wq([[a, 9.0, 0.1], [b, 9.0, 0.1], [b, 9.0, 2.98], [a, 9.0, 2.98]], '#cfe6f6', 'rgba(60,80,100,0.9)'); } ctx.restore();
  for (const x of [2.5, 6.0, 9.5]) wglow([x, 4.5, 4.2], 3.4, '255,230,180', 0.2);
}
// ---------------------------------------------------------------- the caf\u00e9 across from campus (morning): 0..10 x 0..8
function set11Cafe(t) {
  wSlab(-0.4, -0.4, 10.6, 10.4, 0, 1.4, '#3a3634', [70, 60, 54]);
  wq([[-0.4, 8.3, 0.004], [10.6, 8.3, 0.004], [10.6, 10.4, 0.004], [-0.4, 10.4, 0.004]], '#9a948c');
  wq([[0, 0, 0.08], [10, 0, 0.08], [10, 8, 0.08], [0, 8, 0.08]], '#a87e56'); ctx.strokeStyle = 'rgba(60,36,20,0.35)'; ctx.lineWidth = Math.max(0.3, IS * 0.01); ctx.beginPath(); for (let y = 0.4; y < 8; y += 0.4) { const a = ip(0, y, 0.08), b = ip(10, y, 0.08); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); } ctx.stroke();
  ibox(-0.3, -0.3, 0, 10, 0, 3.8, [150, 78, 58], { lw: 0.6 }); ibox(-0.3, 0, 0, 0, 8, 3.8, [226, 214, 190], { lw: 0.6 });
  ctx.strokeStyle = 'rgba(90,40,28,0.5)'; ctx.lineWidth = Math.max(0.3, IS * 0.012); ctx.beginPath(); for (let z = 0.3; z < 3.8; z += 0.3) { const a = ip(0, 0.01, z), b = ip(10, 0.01, z); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); } ctx.stroke();   // bricks
  dgPY(0.01, () => { ctx.save(); ctx.fillStyle = '#1c1c1e'; ctx.fillRect(3.4, 1.6, 4.4, 1.7); ctx.strokeStyle = '#6a4a2a'; ctx.lineWidth = 0.08; ctx.strokeRect(3.4, 1.6, 4.4, 1.7); ctx.restore(); });  // the menu board
  wText('y', 5.6, 0.03, 3.0, 'COFFEE', 0.36, '#fff3d0', null, null); wText('y', 5.6, 0.03, 2.5, 'SMALL \u00b7 MEDIUM \u00b7 LARGE', 0.16, '#f2c878', null, null, '800 PXpx Inter');
  wText('y', 5.6, 0.03, 2.15, 'LATTE \u00b7 MOCHA \u00b7 CROISSANT', 0.14, '#e8e4dc', null, null, '700 PXpx Inter');
  for (const z of [1.5, 2.3]) { ibox(0, 1.2, z - 0.05, 0.32, 5.6, z, [96, 64, 40], { lw: 0.4 }); for (let i = 0; i < 9; i++) ibox(0.05, 1.35 + i * 0.47, z, 0.28, 1.6 + i * 0.47, z + 0.34, [[120, 80, 40], [60, 90, 60], [170, 120, 60]][i % 3], { lw: 0.25 }); }   // coffee bags
  wText('x', 0.03, 3.4, 3.2, 'CAFE', 0.5, '#5a3a2a', null, null);
  if (typeof cafe12Under === 'function') cafe12Under(t);
  const items = [], st = clamp(sv('steam11', 1));
  items.push({ k: 1.2, fn: () => { ibox(0.1, 1.0, 0, 0.9, 5.4, 0.95, [110, 74, 48], { lw: 0.5 }); ibox(0.1, 1.0, 0.95, 0.9, 5.4, 1.0, [220, 214, 204], { lw: 0.4 }); } });        // the back counter
  items.push({ k: 2.4 + 3.2, fn: () => { ibox(2.0, 1.0, 0, 2.8, 5.4, 1.02, [124, 82, 50], { lw: 0.6 }); ibox(1.95, 0.95, 1.02, 2.85, 5.45, 1.1, [232, 228, 220], { lw: 0.5 });              // the counter
    if (!(typeof cafe12Station === 'function' && cafe12Station(t))) { ibox(2.05, 1.25, 1.1, 2.75, 2.1, 1.7, [190, 194, 202], { lw: 0.5 }); ibox(2.1, 1.3, 1.7, 2.7, 2.05, 1.78, [120, 124, 132], { lw: 0.4 }); const gg = ip(2.76, 1.68, 1.5); ctx.beginPath(); ctx.arc(gg[0], gg[1], IS * 0.07, 0, 7); ctx.fillStyle = '#f2f2f2'; ctx.fill(); ctx.strokeStyle = '#222'; ctx.stroke(); }
    ibox(2.2, 2.9, 1.1, 2.6, 3.4, 1.42, [30, 30, 34], { lw: 0.4 });                                                                                                        // the till
    ctx.save(); ctx.globalAlpha = 0.45; ibox(2.05, 3.9, 1.1, 2.75, 5.3, 1.7, [200, 230, 240], { lw: 0.4 }); ctx.restore(); for (let i = 0; i < 4; i++) { const p = ip(2.4, 4.1 + i * 0.32, 1.22); ctx.beginPath(); ctx.ellipse(p[0], p[1], IS * 0.12, IS * 0.06, -0.3, 0, 7); ctx.fillStyle = '#d89a48'; ctx.fill(); ctx.strokeStyle = 'rgba(90,50,20,0.8)'; ctx.stroke(); }
    for (let i = 0; i < 5; i++) icyl(2.45, 2.35, 1.1 + i * 0.09, 0.09, 0.09, [244, 242, 236], { lw: 0.2 });                                                                 // cups
    const s = clamp(sv('sign11', 0)); if (s > 0.01) { ctx.save(); ctx.globalAlpha = s; wText('x', 2.86, 3.2, 0.62, 'UNDER NEW MANAGEMENT', 0.17, '#fff', '#1d6a3a', '#fff', '800 PXpx Inter'); ctx.restore(); } } });
  const TB = [[4.6, 2.2], [7.0, 2.4], [4.8, 5.4], [7.4, 5.8]];
  TB.forEach(([x, y], i) => { items.push({ k: x + y + 0.01, fn: () => { wTable(x, y, 0.42, [236, 232, 224]); if (i % 2 === 0) icyl(x + 0.1, y - 0.1, 0.77, 0.07, 0.12, [244, 242, 236], { lw: 0.2 }); } });
    items.push({ k: x - 0.65 + y - 0.02, fn: () => wChair(x - 0.65, y, 1, [70, 90, 70]) }); items.push({ k: x + 0.65 + y - 0.02, fn: () => wChair(x + 0.65, y, -1, [70, 90, 70]) }); });
  items.push({ k: 9.4 + 0.8, fn: () => wPlant(9.4, 0.7, 0.08, 1.1) }); items.push({ k: 0.6 + 7.4, fn: () => wPlant(0.6, 7.4, 0.08, 1.0) });
  ibox(0, 7.9, 0.08, 3.6, 8.1, 0.6, [150, 78, 58], { lw: 0.5 }); ibox(5.4, 7.9, 0.08, 10, 8.1, 0.6, [150, 78, 58], { lw: 0.5 });
  if (typeof cafe12Chandelier === 'function') items.push({ k: 9.5, fn: () => cafe12Chandelier(t) });
  wActors(t, items); wDraw(items);
  if (typeof cafe12Spill === 'function') cafe12Spill(t);
  ibox(9.9, 0, 0.08, 10.1, 8.1, 0.6, [150, 78, 58], { lw: 0.5 });
  if (st > 0.01) for (let i = 0; i < 6; i++) { const u = (t * 0.5 + i / 6) % 1, q = ip(2.5 + 0.1 * Math.sin(t * 2 + i), 1.6, 1.8 + 1.0 * u); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.06 + 0.1 * u), 0, 7); ctx.fillStyle = `rgba(255,255,255,${0.35 * (1 - u) * st})`; ctx.fill(); }
  for (const x of [3, 6.5]) wglow([x, 4.0, 3.6], 3.2, '255,220,170', 0.2);
}
// ---------------------------------------------------------------- screen overlays: the portfolio app, the sale contract
function post11(t) {
  const iv = clamp(sv('inv11', 0)), dl = clamp(sv('deal11', 0)); if (iv + dl <= 0.001) return;
  ctx.save(); ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  if (iv > 0.01) { const y = lerp(vh + 400, vh * 0.47, eOutBack(clamp(iv * 4), 1.2)), tap = clamp(sv('invTap11', 0)), done = clamp(sv('invDone11', 0)), u = clamp((iv - 0.25) / 0.75);
    ctx.translate(vw / 2, y); ctx.rotate(0.03); ctx.beginPath(); ctx.roundRect(-160, -310, 320, 620, 40); ctx.fillStyle = '#14151b'; ctx.fill(); ctx.strokeStyle = '#000'; ctx.lineWidth = 5; ctx.stroke();
    ctx.beginPath(); ctx.roundRect(-144, -292, 288, 584, 28); const g = ctx.createLinearGradient(0, -292, 0, 292); g.addColorStop(0, '#0f2a22'); g.addColorStop(1, '#07140f'); ctx.fillStyle = g; ctx.fill();
    ctx.fillStyle = '#bff5d8'; ctx.font = '800 20px Inter'; ctx.fillText('MY PORTFOLIO', 0, -240); ctx.fillStyle = '#7fbf9f'; ctx.font = '700 13px Inter'; ctx.fillText('THE WHOLE MARKET \u00b7 ONE FUND', 0, -212);
    const X0 = -120, X1 = 120, Y0 = 60, Y1 = -160, N = 60; ctx.strokeStyle = 'rgba(140,255,190,0.12)'; ctx.lineWidth = 1; for (let i = 0; i < 5; i++) { ctx.beginPath(); ctx.moveTo(X0, lerp(Y0, Y1, i / 4)); ctx.lineTo(X1, lerp(Y0, Y1, i / 4)); ctx.stroke(); }
    const pt = i => { const s = i / N; return [lerp(X0, X1, s), lerp(Y0, Y1, Math.pow(s, 1.6) * 0.92 + 0.04) + 9 * Math.sin(i * 1.9) * (0.3 + 0.7 * hash(i, 9601)) * (1 - 0.5 * s)]; };
    const n = Math.max(1, Math.round(N * u)); ctx.beginPath(); for (let i = 0; i <= n; i++) { const p = pt(i); i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); }
    ctx.strokeStyle = '#8cff9a'; ctx.lineWidth = 4; ctx.lineJoin = 'round'; ctx.stroke(); const e = pt(n); ctx.lineTo(e[0], Y0 + 10); ctx.lineTo(X0, Y0 + 10); ctx.closePath(); const gf = ctx.createLinearGradient(0, Y1, 0, Y0); gf.addColorStop(0, 'rgba(140,255,154,0.35)'); gf.addColorStop(1, 'rgba(140,255,154,0)'); ctx.fillStyle = gf; ctx.fill();
    ctx.beginPath(); ctx.arc(e[0], e[1], 7 + 2 * Math.sin(t * 8), 0, 7); ctx.fillStyle = '#eaffef'; ctx.fill();
    ctx.fillStyle = '#7fbf9f'; ctx.font = '700 12px Inter'; ctx.fillText('WORKING 24/7 \u00b7 EVEN WHILE YOU SLEEP', 0, 98);
    const bs = 1 - 0.08 * Math.sin(clamp(tap) * PI); ctx.save(); ctx.translate(0, 170); ctx.scale(bs, bs); ctx.beginPath(); ctx.roundRect(-110, -34, 220, 68, 20); ctx.fillStyle = tap > 0.4 ? '#1d9a3a' : '#2ec25a'; ctx.fill(); ctx.fillStyle = '#fff'; ctx.font = '400 30px Anton'; ctx.fillText(tap > 0.4 ? 'INVESTED \u2713' : 'INVEST', 0, 2); ctx.restore();
    if (tap > 0.01 && tap < 0.99) { ctx.beginPath(); ctx.arc(30, 190, 16 + 30 * tap, 0, 7); ctx.strokeStyle = `rgba(255,255,255,${1 - tap})`; ctx.lineWidth = 4; ctx.stroke(); }
    if (done > 0.01) { const ny = lerp(-420, -120, eOutBack(done, 1.6)); ctx.globalAlpha = clamp(done * 3); ctx.beginPath(); ctx.roundRect(-130, ny - 40, 260, 80, 18); ctx.fillStyle = 'rgba(245,255,248,0.97)'; ctx.fill(); ctx.strokeStyle = '#8cff9a'; ctx.lineWidth = 3; ctx.stroke(); ctx.fillStyle = '#1d6a3a'; ctx.font = '400 26px Anton'; ctx.fillText('ORDER FILLED', 0, ny - 6); ctx.fillStyle = '#55605a'; ctx.font = '700 11px Inter'; ctx.fillText('NOBODY GETS A NOTIFICATION BUT YOU', 0, ny + 22); ctx.globalAlpha = 1; }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
  if (dl > 0.01) { const y = lerp(vh + 500, vh * 0.46, eOutBack(clamp(dl * 3.4), 1.1)), sg = clamp(sv('dealSign11', 0)), sp = clamp(sv('dealStamp11', 0));
    ctx.translate(vw / 2, y); ctx.rotate(-0.035); ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 30; ctx.fillStyle = '#f6f0e0'; ctx.fillRect(-200, -280, 400, 560); ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(60,40,20,0.6)'; ctx.lineWidth = 2; ctx.strokeRect(-200, -280, 400, 560);
    ctx.fillStyle = '#2a1e12'; ctx.font = '400 34px Anton'; ctx.fillText('SALE CONTRACT', 0, -228); ctx.font = '700 14px Inter'; ctx.fillStyle = '#5a4a3a'; ctx.fillText('THE CAFE ACROSS FROM CAMPUS', 0, -194);
    ctx.textAlign = 'left'; ctx.fillStyle = '#7a6a5a'; ctx.font = '800 12px Inter'; ctx.fillText('SELLER', -170, -146); ctx.fillText('BUYER', -170, -84);
    ctx.fillStyle = '#2a1e12'; ctx.font = '700 17px Inter'; ctx.fillText('The owner (retiring)', -170, -122); ctx.font = '800 20px Inter'; ctx.fillText('ZERO HOLDINGS LLC', -170, -58);
    ctx.fillStyle = 'rgba(60,40,20,0.35)'; for (let i = 0; i < 7; i++) ctx.fillRect(-170, -14 + i * 22, i === 6 ? 180 : 340, 6);
    ctx.fillStyle = '#7a6a5a'; ctx.font = '800 12px Inter'; ctx.fillText('SIGNATURE', -170, 186); ctx.strokeStyle = '#7a6a5a'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(-170, 228); ctx.lineTo(20, 228); ctx.stroke();
    if (sg > 0.01) { ctx.beginPath(); const n = Math.round(60 * sg); for (let i = 0; i <= n; i++) { const s = i / 60, x = -160 + s * 170, yy = 214 - 14 * Math.sin(s * 19) * (0.6 + 0.4 * Math.sin(s * 7)) - 6 * s; i ? ctx.lineTo(x, yy) : ctx.moveTo(x, yy); } ctx.strokeStyle = '#1a2a6a'; ctx.lineWidth = 3; ctx.lineCap = 'round'; ctx.stroke(); }
    if (sp > 0.01) { const k = lerp(2.2, 1, eOut3(clamp(sp * 2))); ctx.save(); ctx.translate(100, 140); ctx.rotate(-0.28); ctx.scale(k, k); ctx.globalAlpha = clamp(sp * 3); ctx.strokeStyle = '#c8283c'; ctx.lineWidth = 6; ctx.strokeRect(-92, -38, 184, 76); ctx.fillStyle = '#c8283c'; ctx.textAlign = 'center'; ctx.font = '400 54px Anton'; ctx.fillText('SOLD', 0, 4); ctx.restore(); }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
  ctx.restore();
}
