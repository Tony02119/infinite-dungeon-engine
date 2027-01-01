// =================================================================== INFINITE DUNGEON · Day 7 (29 Nov 2026): the magical armory, the labyrinth and the Minotaur
// Votes of Day 6: Instagram @gedits710 (159 likes): a magical armory, armor that protects the skeletons against magic and swords of dark magic (poison or shadow);
// TikTok ED (5 likes): a labyrinth room with a Minotaur, where people get lost and get hunted down with no escape. Zero reaches 1,000 XP: the vote of Day 7 picks his form.
// ST keys · armory (left end of coil 3): arB (0..1 dig, walls, racks, runes) arGlow (0..1 the runes flare)
//   labyrinth (left end of coil 2, a big room in the left face): lbB (0..1 dig, the walls rise from the back, the torches) lbT (0..1 torches) lbCarve (0..1 a dragon carved
//   on the back wall of the lair: the hidden clue) lbRed (0..1 the brazier of the lair flares) lbDust (0..1)
//   the Minotaur: mnP [x, y, z] or mnPath [x0, y0, x1, y1, ...] (flat) + mnU (metres along it); mnf mnA mnK mnRise (0 kneeling asleep, 1 standing) mnWalk mnRun mnRoar mnSwing mnEye mnPh mnSteam mnSniff
//   skeleton gear: parm (0..1 armor) pswk (1 poison, 2 shadow, 3 alternate) pwI + pward (one skeleton's anti-magic shield flashes) pgear (0..1 the gear flies on, staggered)
//   night 7: battle mage bmU (heroes' way) or bmP; bmf bmA bmAtk (0..1 staff swing) bmDown (0..1 he falls) bmHurt (0..1 green / violet) · knight bkU (heroes' way) or bkPath + bkPU (maze);
//   bkf bkA bkRun bkFear bkTorch (0..1 a torch instead of the shield) bkTorchDrop (0..1 the torch falls and goes out) · bolt: mgBolt (0..1) mgS [x, y, z] mgT [x, y, z] mgRic (0..1) mgR [x, y, z]
//   slashes: sl1 (0..1) sl1P [x, y, z] sl1K (1 poison, 2 shadow) sl1f · sl2 sl2P sl2K sl2f · pick: pkA (0..1) pkS (px) pkY (screen y of the feet) pkSel (-1 hob, 1 shaman)
const DGLZ = j => { const H = DGK.sp, e0 = H.e0 * 180 / PI; return DGK.rm.lz + H.P * (j + (90 + H.hw - e0) / 360) - 0.1; };            // the floor at the left end of coil j
const DGAR = { x0: -20.0, x1: -13.6, y0: -2.6, zf: DGLZ(3) }; DGAR.zc = DGAR.zf + 6.2;
const DGL = { N: 10, x1: -40.5, zf: DGLZ(2), px1: -13.4, py0: -2.7, ph: 3.3, wh: 2.0, ww: 0.3, cw: 2.1, hc: 5.5 };                 // 30 Nov (Tony): a big square maze, 10 x 10, three times the first one
DGL.S = DGL.N * (DGL.ww + DGL.cw) + DGL.ww; DGL.x0 = DGL.x1 - DGL.S; DGL.y0 = -DGL.S; DGL.zc = DGL.zf + DGL.hc;
// ---------------------------------------------------------------- the maze: 10 x 10 cells (cx 0..9 from the left, cy 0..9 from the back), a perfect maze (seed 727) plus one hidden loop.
// The cavern is seen through a window shaped like its own silhouette (the rock above and in front of it is cut along the view, so the cut planes are edge-on).
// The way in: the front right cell (9, 9), from the passage along the face (the tunnel is walled just after its door). The way out: a stairwell in the front left cell (0, 9),
// down to the chamber of the Heart, under the maze. The lair of the Minotaur: the four cells in the middle (4..5, 4..5), its door on the left (3, 5);
// his shortcut: the corridor of column 1, down to (1, 9), one step from the stairs.
const DGMZ = (() => {
  const N = DGL.N, E = new Set(), add = (a, b, c, d) => { E.add(`${a},${b}|${c},${d}`); E.add(`${c},${d}|${a},${b}`); };
  '0001,0102,0111,0212,0304,0313,0405,0506,0607,0708,0809,0919,1011,1020,1222,1323,1415,1516,1525,1617,1718,1819,1929,2021,2131,2232,2324,2434,2535,2627,2636,2737,2829,2838,2939,3031,3040,3233,3343,3435,3545,3646,3738,3747,4041,4050,4142,4252,4353,4445,4454,4555,4656,4849,4858,4959,5060,5161,5262,5363,5455,5657,5758,5969,6061,6272,6364,6465,6566,6667,6768,6777,6869,7071,7080,7172,7374,7383,7484,7576,7677,7787,7879,7888,7989,8090,8182,8191,8283,8494,8586,8595,8696,8898,8999,9091,9192,9293,9495,9697,9798'
    .split(',').forEach(s => add(+s[0], +s[1], +s[2], +s[3]));
  const X = [], Y = []; let x = DGL.x0; for (let i = 0; i <= 2 * N; i++) { const w = i % 2 ? DGL.cw : DGL.ww; X.push([x, x + w]); x += w; } let y = DGL.y0; for (let j = 0; j <= 2 * N; j++) { const w = j % 2 ? DGL.cw : DGL.ww; Y.push([y, y + w]); y += w; }
  const open = (a, b, c, d) => E.has(`${a},${b}|${c},${d}`), B = [];
  for (let i = 1; i <= 2 * N; i++) for (let j = 1; j <= 2 * N - 1; j++) { const ei = i % 2 === 0, ej = j % 2 === 0; if (!ei && !ej) continue;
    let solid = true;
    if (i === 2 * N) solid = !(j === 2 * N - 1);                                                     // the right side of the maze; the way in at the front
    else if (ei && !ej) solid = !open(i / 2 - 1, (j - 1) / 2, i / 2, (j - 1) / 2); else if (!ei && ej) solid = !open((i - 1) / 2, j / 2 - 1, (i - 1) / 2, j / 2);
    else { const cx = i / 2, cy = j / 2; solid = !(open(cx - 1, cy - 1, cx, cy - 1) && open(cx - 1, cy, cx, cy) && open(cx - 1, cy - 1, cx - 1, cy) && open(cx, cy - 1, cx, cy)); }
    if (solid) B.push({ i, j, post: ei && ej, x0: X[i][0], x1: X[i][1], y0: Y[j][0], y1: Y[j][1] }); }
  return { X, Y, B, open, c: (cx, cy) => [(X[2 * cx + 1][0] + X[2 * cx + 1][1]) / 2, (Y[2 * cy + 1][0] + Y[2 * cy + 1][1]) / 2] };
})();
// the chamber of the Heart, under the front left of the maze, and the stairs down to it along the cut
const DGHR = { x0: DGL.x0 + DGL.ww, x1: -42.0, y0: -6.6, zf: DGL.zf - 9.4, zc: DGL.zf - 0.9, sw: 1.8, n: 22, run: 0.46 };
DGHR.hx0 = DGHR.x0; DGHR.hx1 = DGL.x0 + DGL.ww + DGL.cw; DGHR.rise = (DGL.zf - DGHR.zf) / DGHR.n; DGHR.xb = DGHR.hx0 + (DGHR.n - 1) * DGHR.run;
const DGHC = [-49.6, -3.3];
function dgLabCell(cx, cy) { return DGMZ.c(cx, cy); }
function dgPolyAt(path, u, z) {                                                               // a point along a polyline [x0, y0, x1, y1, ...] (flat: a list of pairs would be read as keyframes) at u metres; f = which way it faces on screen
  if (typeof path[0] === 'number') { const q = []; for (let j = 0; j + 1 < path.length; j += 2) q.push([path[j], path[j + 1]]); path = q; }
  let i = 0, L = 0; u = Math.max(0, u);
  for (; i < path.length - 1; i++) { const d = Math.hypot(path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1]); if (L + d >= u || i === path.length - 2) { const v = d > 1e-6 ? clamp((u - L) / d) : 0, a = path[i], b = path[i + 1]; return { P: [lerp(a[0], b[0], v), lerp(a[1], b[1], v), z], f: (b[0] - a[0]) - (b[1] - a[1]) >= 0 ? 1 : -1 }; } L += d; }
  const a = path[path.length - 1]; return { P: [a[0], a[1], z], f: 1 };
}
function dgLabIn(P) { const L = DGL; return (P[0] >= L.x0 && P[0] <= L.x1 && P[1] >= L.y0 && P[1] <= 0.05 && P[2] > L.zf - 0.6 && P[2] < L.zc) || (P[0] > L.x1 && P[0] <= L.px1 + 0.3 && P[1] >= L.py0 && P[1] <= 0.05 && P[2] > L.zf - 0.6 && P[2] < L.zf + L.ph); }
function dgHrtIn(P) { const R = DGHR; return P[0] >= R.x0 - 0.05 && P[0] <= R.x1 && P[1] >= R.y0 && P[1] <= 0.05 && P[2] > R.zf - 0.6 && P[2] < DGL.zf - 0.35; }
function dgArmIn(P) { const A = DGAR; return P[0] >= A.x0 && P[0] <= A.x1 && P[1] >= A.y0 && P[1] <= 0.05 && P[2] > A.zf - 0.6 && P[2] < A.zc; }
function dgLabClip() { const L = DGL, S = L.S; return [[L.x0, 0, L.zf], [L.px1, 0, L.zf], [L.px1, 0, L.zf + L.ph - 0.6], [L.px1 - 0.6, 0, L.zf + L.ph], [L.x1 + L.ph, 0, L.zf + L.ph], [L.x1 + S, 0, L.zf + S], [L.x1 + S, 0, L.zc + S], [L.x0 + S, 0, L.zc + S], [L.x0, 0, L.zc]]; }   // the silhouette of the cavern (and the passage) on the face
function dgHrtClip() { const R = DGHR, L = DGL; return [[R.x0, 0, R.zf], [R.x1, 0, R.zf], [R.x1, 0, R.zc], [R.hx1, 0, R.zc], [R.hx1, 0, L.zf], [R.hx0, 0, L.zf]]; }
function dgPolyHas(P, u, v) { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const a = P[i], b = P[j]; if ((a[1] > v) !== (b[1] > v) && u < (b[0] - a[0]) * (v - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; }
function dgLabHole(u, z) { if (sv('lbB', 0) <= 0.001) return false; const f = C => C.map(q => [q[0], q[2]]); return dgPolyHas(f(dgLabClip()), u, z) || (sv('hMoved', 0) > 0.5 && dgPolyHas(f(dgHrtClip()), u, z)); }   // a crystal of the face would sit in a hole: skip it
function dgArmClip() { const A = DGAR, m = (A.x0 + A.x1) / 2, w = (A.x1 - A.x0) / 2, pts = [[A.x0, 0, A.zf], [A.x1, 0, A.zf], [A.x1, 0, A.zc - 1.2]]; for (let k = 1; k < 12; k++) { const a = k / 12 * PI; pts.push([m + Math.cos(a) * w, 0, A.zc - 1.2 + Math.sin(a) * 1.2]); } pts.push([A.x0, 0, A.zc - 1.2]); return pts; }
const eo3 = u => 1 - Math.pow(1 - clamp(u), 3);
// ---------------------------------------------------------------- armor with runes (for the skeletons and the stands): in a sprite frame, metres, facing +x; g = 0..1 how much of it is on
function dgRuneArmor(g, rune, part) {                                                       // part: 1 the body, 2 the helmet, 3 both
  if (g <= 0.01) return; const e = eOutBack(clamp(g), 1.6), R = `rgba(${lerp(90, 200, rune) | 0},${lerp(200, 250, rune) | 0},255,${0.65 + 0.35 * rune})`, sk = part & 2;
  ctx.save(); ctx.translate(0, -0.95); ctx.scale(e, e); ctx.translate(0, 0.95);
  if (part & 1) {
  ctx.beginPath(); ctx.moveTo(-0.24, -1.12); ctx.quadraticCurveTo(0.02, -1.2, 0.26, -1.1); ctx.lineTo(0.22, -0.82); ctx.quadraticCurveTo(0.02, -0.7, -0.2, -0.82); ctx.closePath(); dgBlobF('#4a5470', 0.03);            // breastplate
  ctx.fillStyle = 'rgba(255,255,255,0.16)'; ctx.beginPath(); ctx.moveTo(0.06, -1.14); ctx.lineTo(0.2, -1.1); ctx.lineTo(0.17, -0.88); ctx.lineTo(0.06, -0.84); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.moveTo(-0.2, -0.82); ctx.lineTo(-0.19, -0.66); ctx.lineTo(0.2, -0.66); ctx.lineTo(0.22, -0.82); ctx.closePath(); dgBlobF('#3a4258', 0.025);                                           // fauld
  for (const sx of [-0.25, 0.26]) { ctx.beginPath(); ctx.ellipse(sx, -1.1, 0.13, 0.09, sx > 0 ? -0.3 : 0.3, PI, 2 * PI); ctx.lineTo(sx + 0.13, -1.06); ctx.lineTo(sx - 0.13, -1.06); ctx.closePath(); dgBlobF('#58627e', 0.022); }   // pauldrons
  ctx.strokeStyle = R; ctx.lineWidth = 0.028; ctx.beginPath(); ctx.moveTo(0.02, -1.1); ctx.lineTo(0.02, -0.8); ctx.moveTo(-0.08, -1.0); ctx.lineTo(0.02, -0.92); ctx.lineTo(0.12, -1.0); ctx.moveTo(-0.07, -0.86); ctx.lineTo(0.11, -0.86); ctx.stroke();       // the rune on the chest
  ctx.beginPath(); ctx.arc(0.02, -0.95, 0.06, 0, 2 * PI); ctx.stroke(); }
  if (sk) { ctx.beginPath(); ctx.moveTo(-0.23, -1.38); ctx.bezierCurveTo(-0.26, -1.72, 0.27, -1.72, 0.25, -1.38); ctx.lineTo(0.25, -1.32); ctx.lineTo(0.06, -1.34); ctx.lineTo(0.03, -1.22); ctx.lineTo(-0.0, -1.34); ctx.lineTo(-0.23, -1.32); ctx.closePath(); dgBlobF('#4e5874', 0.026);   // helmet with a nose guard
    ctx.fillStyle = 'rgba(255,255,255,0.18)'; ctx.beginPath(); ctx.ellipse(0.08, -1.6, 0.09, 0.04, -0.2, 0, 2 * PI); ctx.fill();
    ctx.beginPath(); ctx.moveTo(-0.16, -1.62); ctx.quadraticCurveTo(-0.32, -1.78, -0.3, -1.9); ctx.quadraticCurveTo(-0.22, -1.76, -0.08, -1.66); ctx.closePath(); dgBlobF('#d8d0bc', 0.018);            // a small horn on the helmet
    ctx.strokeStyle = R; ctx.lineWidth = 0.024; ctx.beginPath(); ctx.moveTo(-0.12, -1.48); ctx.lineTo(0.18, -1.48); ctx.stroke(); }
  ctx.restore();
}
// a sword of dark magic: k = 1 poison, 2 shadow (in the frame of the blade: grip at 0, the blade goes up to -0.78)
function dgDarkBlade(k, t, sd) {
  const pz = k === 1, edge = pz ? '#7cf08a' : '#c09cff', core = pz ? '#1f6a34' : '#1c1028';
  ctx.beginPath(); ctx.moveTo(-0.045, 0.03); ctx.lineTo(-0.04, -0.66); ctx.lineTo(0.0, -0.8); ctx.lineTo(0.045, -0.64); ctx.lineTo(0.045, 0.03); ctx.closePath(); ctx.fillStyle = core; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.02; ctx.stroke();
  ctx.beginPath(); ctx.moveTo(-0.025, -0.02); ctx.lineTo(-0.02, -0.64); ctx.lineTo(0.0, -0.74); ctx.strokeStyle = edge; ctx.lineWidth = 0.022; ctx.stroke();
  if (!pz) { ctx.beginPath(); ctx.moveTo(-0.04, -0.3); ctx.lineTo(-0.09, -0.36); ctx.lineTo(-0.04, -0.4); ctx.moveTo(0.045, -0.5); ctx.lineTo(0.1, -0.56); ctx.lineTo(0.045, -0.6); ctx.strokeStyle = core; ctx.lineWidth = 0.03; ctx.stroke(); }
  ctx.beginPath(); ctx.rect(-0.12, 0.0, 0.24, 0.05); dgBlobF(pz ? '#2c3a2a' : '#2a2034', 0.018); ctx.beginPath(); ctx.arc(0, 0.12, 0.035, 0, 7); dgBlobF(pz ? '#5adc6a' : '#a070ff', 0.015);
}
function dgBladeFx(k, base, tip, t, sd, clip, a) {                                           // drips of poison, or smoke of shadow, along a blade (screen points)
  if (a <= 0.01) return; dgEmitC(clip, () => { const pz = k === 1, col = pz ? '110,255,130' : '170,110,255', L = Math.hypot(tip[0] - base[0], tip[1] - base[1]);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; ctx.strokeStyle = `rgba(${col},${0.35 * a})`; ctx.lineWidth = Math.max(1.5, L * 0.14); ctx.beginPath(); ctx.moveTo(base[0], base[1]); ctx.lineTo(tip[0], tip[1]); ctx.stroke();
    ctx.strokeStyle = `rgba(${pz ? '220,255,220' : '235,220,255'},${0.8 * a})`; ctx.lineWidth = Math.max(0.6, L * 0.035); ctx.stroke(); ctx.restore();
    if (pz) for (let i = 0; i < 3; i++) { const u = (t * 0.9 + hash(i, sd) + i * 0.33) % 1, v = 0.35 + 0.6 * hash(i, sd + 1), x = lerp(base[0], tip[0], v), y = lerp(base[1], tip[1], v) + u * u * L * 1.4, r = Math.max(0.8, L * 0.045 * (1 - 0.5 * u));
      ctx.beginPath(); ctx.ellipse(x, y, r * 0.8, r * 1.2, 0, 0, 2 * PI); ctx.fillStyle = `rgba(120,255,140,${0.85 * (1 - u) * a})`; ctx.fill(); }
    else for (let i = 0; i < 6; i++) { const u = (t * 0.6 + hash(i, sd) + i / 6) % 1, v = hash(i, sd + 2), x = lerp(base[0], tip[0], v) + Math.sin(t * 2 + i) * L * 0.12 * u, y = lerp(base[1], tip[1], v) - u * L * 0.7, r = Math.max(1, L * (0.06 + 0.12 * u));
      const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(60,20,90,${0.55 * (1 - u) * a})`); g.addColorStop(1, 'rgba(30,10,50,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); }
    glow16(lerp2(base, tip, 0.6), L * 0.6, col, 0.35 * a); });
}
function lerp2(a, b, u) { return [lerp(a[0], b[0], u), lerp(a[1], b[1], u)]; }
function dgWard(c, r, a, t) {                                                                 // the anti-magic shield: a bubble of runes and hexagons (screen centre, radius px)
  if (a <= 0.01) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.translate(c[0], c[1]);
  const g = ctx.createRadialGradient(0, 0, r * 0.5, 0, 0, r); g.addColorStop(0, `rgba(80,180,255,${0.05 * a})`); g.addColorStop(0.85, `rgba(120,220,255,${0.32 * a})`); g.addColorStop(1, `rgba(200,245,255,${0.7 * a})`); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(0, 0, r, r * 1.15, 0, 0, 2 * PI); ctx.fill();
  ctx.beginPath(); ctx.ellipse(0, 0, r, r * 1.15, 0, 0, 2 * PI); ctx.clip(); ctx.strokeStyle = `rgba(170,235,255,${0.55 * a})`; ctx.lineWidth = Math.max(0.8, r * 0.025); const hs = r * 0.28;
  for (let q = -4; q <= 4; q++) for (let p = -4; p <= 4; p++) { const x = p * hs * 1.5, y = q * hs * 1.732 + (p % 2 ? hs * 0.866 : 0); if (x * x + y * y > r * r * 1.4) continue; ctx.beginPath(); for (let k = 0; k <= 6; k++) { const an = k / 6 * 2 * PI; k ? ctx.lineTo(x + Math.cos(an) * hs, y + Math.sin(an) * hs) : ctx.moveTo(x + Math.cos(an) * hs, y + Math.sin(an) * hs); } ctx.stroke(); }
  ctx.restore();
}
// ---------------------------------------------------------------- blueprints (the vote, before the build): the outline on the face and the plan of the room, glowing blue
function dgBlueprint(clipW, plan, a, t) {
  if (a <= 0.01) return; const S = dgScreen(clipW), e = eOutBack(clamp(a), 1.4); dgEmit(() => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = clamp(a);
    ipath(S); ctx.fillStyle = 'rgba(110,220,255,0.08)'; ctx.fill(); ctx.setLineDash([Math.max(3, IS * 0.3), Math.max(2, IS * 0.2)]); ctx.lineDashOffset = -t * 14; ctx.strokeStyle = 'rgba(130,225,255,0.95)'; ctx.lineWidth = Math.max(1.2, IS * 0.07); ipath(S); ctx.stroke(); ctx.setLineDash([]);
    ctx.save(); ipath(S); ctx.clip(); ctx.strokeStyle = 'rgba(130,225,255,0.55)'; ctx.lineWidth = Math.max(0.8, IS * 0.045); plan(e); ctx.restore(); ctx.restore(); });
}
function dgLabGhost(t) {
  const a = clamp(sv('lbGhost', 0)); if (a <= 0.01) return; const L = DGL;
  dgBlueprint(dgLabClip(), e => { for (const B of DGMZ.B) { const x0 = B.x0, x1 = B.x1, y0 = B.y0, y1 = B.y1, z = L.zf, h = L.wh * e; ctx.beginPath(); for (const [x, y] of [[x0, y1], [x1, y1], [x1, y0]]) { const p = ip(x, y, z), q = ip(x, y, z + h); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); }
      const T = [ip(x0, y1, z + h), ip(x1, y1, z + h), ip(x1, y0, z + h), ip(x0, y0, z + h)]; ctx.moveTo(T[0][0], T[0][1]); for (const q of T.slice(1)) ctx.lineTo(q[0], q[1]); ctx.closePath(); ctx.stroke(); } }, a, t);
  const c = ip((L.x0 + L.x1) / 2, L.y0 / 2, L.zf + 2.5), px = Math.max(16, IS * 2.2); dgEmit(() => { ctx.save(); ctx.globalAlpha = clamp(a * 1.5 - 0.5); ctx.font = `400 ${px}px Anton`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = 'rgba(150,230,255,0.95)'; ctx.fillText('?', c[0], c[1]); ctx.restore(); });
}
function dgArmGhost(t) {
  const a = clamp(sv('arGhost', 0)); if (a <= 0.01) return; const A = DGAR;
  dgBlueprint(dgArmClip(), e => { for (const [x, y] of [[A.x0 + 1.5, -1.9], [(A.x0 + A.x1) / 2, -2.2], [A.x1 - 1.5, -1.9]]) { const b = ip(x, y, A.zf), q = ip(x, y, A.zf + 1.6 * e); ctx.beginPath(); ctx.moveTo(b[0], b[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); ctx.beginPath(); ctx.arc(q[0], q[1], IS * 0.2, 0, 7); ctx.stroke(); }
    const c = ip((A.x0 + A.x1) / 2, -1.5, A.zf); ctx.beginPath(); ctx.ellipse(c[0], c[1], IS * 1.0 * IRS * e, IS * 0.58 * IRS * e, 0, 0, 2 * PI); ctx.stroke(); }, a, t);
}
// ---------------------------------------------------------------- the armory: an alcove at the left end of coil 3 (racks of swords, armor stands, a circle of runes)
function dgArmory(t) {
  const b = clamp(sv('arB', 0)); if (b <= 0.001) { dgArmGhost(t); return; }
  const A = DGAR, clipW = dgArmClip(), clipS = dgScreen(clipW), dig = clamp(b / 0.35), bld = clamp((b - 0.35) / 0.35), prop = clamp((b - 0.7) / 0.2), rn = clamp((b - 0.9) / 0.1), gl = clamp(rn * 0.7 + sv('arGlow', 0)), lw = Math.max(0.4, IS * 0.02), bw = eo3(bld);
  ctx.save(); ipath(clipS); ctx.clip();
  if (dig < 0.999) { const c = ip((A.x0 + A.x1) / 2, A.y0 * 0.6, A.zf + 1.6), R = IS * 9 * eo3(dig) + 2; ctx.beginPath(); ctx.arc(c[0], c[1], R, 0, 7); ctx.clip(); }
  ctx.fillStyle = '#0c0a12'; ctx.fillRect(0, 0, vw, vh);
  dgPY(A.y0, () => { dgRaw(A.x0, A.x1, A.zf, A.zc, 7201); if (bld > 0) dgBricks(A.x0, A.x1, A.zf, lerp(A.zf, A.zc, bw), 0.8, 0.42, 7211, [104, 108, 134], 0.86);
    if (prop > 0.01) { const e = eOutBack(prop, 1.4);                                                                                                        // the sigil on the back wall, two racks of swords
      ctx.save(); ctx.translate((A.x0 + A.x1) / 2, A.zf + 2.55); ctx.scale(e, e); ctx.strokeStyle = `rgba(${lerp(60, 160, gl) | 0},${lerp(110, 230, gl) | 0},${lerp(170, 255, gl) | 0},0.95)`; ctx.lineWidth = 0.07; ctx.beginPath(); ctx.arc(0, 0, 0.62, 0, 2 * PI); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 0, 0.44, 0, 2 * PI); ctx.stroke();
        for (let k = 0; k < 6; k++) { const an = k / 6 * 2 * PI + 0.26; ctx.beginPath(); ctx.moveTo(Math.cos(an) * 0.44, Math.sin(an) * 0.44); ctx.lineTo(Math.cos(an + 2.1) * 0.44, Math.sin(an + 2.1) * 0.44); ctx.stroke(); } ctx.restore();
      for (const [cx, kk] of [[A.x0 + 1.3, 1], [A.x1 - 1.3, 2]]) { ctx.save(); ctx.translate(cx, A.zf + 0.05); ctx.scale(e, e); ctx.fillStyle = '#5a3e2a'; ctx.fillRect(-1.0, 0.0, 2.0, 0.12); ctx.fillRect(-1.0, 1.55, 2.0, 0.12); ctx.fillRect(-0.95, 0, 0.1, 1.7); ctx.fillRect(0.85, 0, 0.1, 1.7);
        for (let i = 0; i < 4; i++) { ctx.save(); ctx.translate(-0.62 + i * 0.42, 0.25); ctx.scale(1.5, -1.5); dgDarkBlade(kk, t, 7300 + i); ctx.restore(); } ctx.restore(); } }
    const g = ctx.createLinearGradient(0, A.zf + 2, 0, A.zc); g.addColorStop(0, 'rgba(4,5,12,0)'); g.addColorStop(1, 'rgba(4,5,12,0.5)'); ctx.fillStyle = g; ctx.fillRect(A.x0, A.zf + 2, A.x1 - A.x0, A.zc - A.zf - 2); });
  dgPX(A.x0, () => { dgRaw(A.y0, 0, A.zf, A.zc, 7221); if (bld > 0) dgBricks(A.y0, 0, A.zf, lerp(A.zf, A.zc, bw), 0.8, 0.42, 7231, [96, 98, 126], 0.7);
    if (prop > 0.01) { const e = eOutBack(prop, 1.4); for (const [u, c] of [[-2.2, '#3f62b0'], [-0.9, '#7a2228']]) { ctx.save(); ctx.translate(u, A.zf + 2.2); ctx.scale(e, e); ctx.beginPath(); ctx.moveTo(-0.4, 0.4); ctx.lineTo(0.4, 0.4); ctx.lineTo(0.36, -0.1); ctx.quadraticCurveTo(0, -0.55, -0.36, -0.1); ctx.closePath(); ctx.fillStyle = '#4a5470'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.04; ctx.stroke();
      ctx.strokeStyle = `rgba(${lerp(60, 160, gl) | 0},${lerp(110, 230, gl) | 0},255,0.9)`; ctx.lineWidth = 0.05; ctx.beginPath(); ctx.moveTo(0, 0.3); ctx.lineTo(0, -0.25); ctx.moveTo(-0.18, 0.1); ctx.lineTo(0, -0.05); ctx.lineTo(0.18, 0.1); ctx.stroke(); ctx.restore(); } } });
  line([ip(A.x0, A.y0, A.zf), ip(A.x0, A.y0, A.zc)], 'rgba(6,8,16,0.7)', Math.max(0.6, IS * 0.05));
  dgPZ(A.zf, () => { ctx.fillStyle = '#2a2532'; ctx.fillRect(A.x0, A.y0, A.x1 - A.x0, -A.y0); if (bld > 0.2) for (let j = 0, y = A.y0; y < -0.05; j++, y += 1.0) for (let i = 0, x = A.x0 - (j % 2) * 0.5; x < A.x1; i++, x += 1.0) { const a = Math.max(x, A.x0), c = Math.min(x + 1, A.x1); if (c - a < 0.1) continue; ctx.fillStyle = rgbk([122, 116, 138], 0.86 + 0.2 * hash(i * 31 + j, 7241)); ctx.fillRect(a + 0.04, y + 0.04, c - a - 0.08, Math.min(1, -y) - 0.08); }
    if (prop > 0.01) { const e = eOutBack(prop, 1.3), cx = (A.x0 + A.x1) / 2, cy = -1.5; ctx.save(); ctx.translate(cx, cy); ctx.scale(e, e); ctx.strokeStyle = `rgba(${lerp(60, 170, gl) | 0},${lerp(120, 235, gl) | 0},255,${0.6 + 0.4 * gl})`; ctx.lineWidth = 0.06;           // the circle of runes on the floor
      ctx.beginPath(); ctx.arc(0, 0, 1.15, 0, 2 * PI); ctx.stroke(); ctx.beginPath(); ctx.arc(0, 0, 0.9, 0, 2 * PI); ctx.stroke(); for (let k = 0; k < 12; k++) { const an = k / 12 * 2 * PI + t * 0.3 * gl; ctx.save(); ctx.rotate(an); ctx.beginPath(); ctx.moveTo(0.95, -0.06); ctx.lineTo(1.1, 0); ctx.lineTo(0.95, 0.06); ctx.moveTo(1.02, -0.08); ctx.lineTo(1.02, 0.08); ctx.stroke(); ctx.restore(); } ctx.restore(); } });
  const items = [], add = (k, fn) => items.push({ k, fn });
  if (prop > 0.01) { const e = eOutBack(clamp(prop * 1.2), 1.5);                                                                                            // three armor stands
    for (const [x, y, sd] of [[A.x0 + 1.5, -1.9, 1], [(A.x0 + A.x1) / 2, -2.2, 2], [A.x1 - 1.5, -1.9, 3]]) add(x + y, () => { dgShadow([x, y, A.zf], 0.3, 0.35); dgIn([x, y, A.zf], 1, 1, () => { ctx.save(); ctx.scale(e, e); dgLimb(0, -0.02, 0, -1.3, 0.06, '#5a3e2a'); dgLimb(-0.24, -0.02, 0.24, -0.02, 0.07, '#5a3e2a');
      ctx.beginPath(); ctx.ellipse(0.02, -1.44, 0.17, 0.16, 0, 0, 2 * PI); dgBlobF('#6a5038', 0.02); dgRuneArmor(1, gl, 3); ctx.restore(); }); });
    add(A.x1 - 0.8 + -0.7, () => dgBrazier(A.x1 - 0.8, -0.7, t, 7400, A.zf, rn, [clipS], 0.85)); }
  if (typeof dgActors === 'function') for (const a of dgActors('arm', t)) items.push(a);
  items.sort((a, b) => a.k - b.k); for (const it of items) it.fn();
  if (dig < 0.999 || (bld > 0 && bld < 0.999)) for (let i = 0; i < 26; i++) { const u = (t * 0.6 + hash(i, 7501)) % 1, q = ip(A.x0 + (A.x1 - A.x0) * hash(i, 7502), A.y0 * hash(i, 7503), A.zf + 0.6 + 3 * hash(i, 7504) + 1.2 * u); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.05 + 0.08 * u), 0, 7); ctx.fillStyle = `rgba(180,170,170,${0.35 * (1 - u)})`; ctx.fill(); }
  ctx.restore();
  if (dig > 0.05) dgLight(ip((A.x0 + A.x1) / 2, -1.6, A.zf + 1.6), IS * 7.5, [255, 190, 130], 0.5 * Math.max(dig * (1 - rn), 0.35), [clipS]);
  if (gl > 0.01) { const c = ip((A.x0 + A.x1) / 2, -1.5, A.zf + 0.3), wl = ip((A.x0 + A.x1) / 2, A.y0, A.zf + 2.55), pl = 0.8 + 0.2 * Math.sin(t * 3); dgLight(c, IS * 7, [110, 200, 255], 0.75 * gl * pl, [clipS]); dgLight(wl, IS * 5, [130, 210, 255], 0.55 * gl, [clipS]);
    dgEmitC(clipS, () => { glow16(c, IS * 2.2, '110,200,255', 0.35 * gl * pl); glow16(wl, IS * 1.5, '140,220,255', 0.4 * gl); }); }
  ipath(clipS); ctx.strokeStyle = 'rgba(8,10,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.lineJoin = 'round'; ctx.stroke();
}
// ---------------------------------------------------------------- the labyrinth
function dgLabWall(x0, y0, x1, y1, z0, h, post, a, sd) {                                     // one block of the maze (stone, lighter top), rising with a
  if (a <= 0.01) return; const z1 = z0 + h * a, col = post ? [118, 112, 138] : [108, 104, 130], lw = Math.max(0.35, IS * 0.018);
  ibox(x0, y0, z0, x1, y1, z1, col, { lw, kl: 0.8, kr: 0.6, kt: 1.0 });
  if (IS > 14 && a > 0.5) { ctx.strokeStyle = 'rgba(20,18,34,0.42)'; ctx.lineWidth = Math.max(0.3, IS * 0.01); ctx.beginPath();
    for (let z = z0 + 0.55; z < z1 - 0.1; z += 0.55) { const A = ip(x0, y1, z), B = ip(x1, y1, z), C = ip(x1, y0, z); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.lineTo(C[0], C[1]); }
    const n = Math.max(1, Math.round((x1 - x0) / 0.7)); for (let k = 1; k < n; k++) { const x = x0 + (x1 - x0) * k / n; for (let z = z0, r = 0; z < z1 - 0.1; z += 0.55, r++) { const xx = x + (r % 2 ? 0.25 : 0); if (xx >= x1) continue; const A = ip(xx, y1, z), B = ip(xx, y1, Math.min(z1, z + 0.55)); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); } }
    const m = Math.max(1, Math.round((y1 - y0) / 0.7)); for (let k = 1; k < m; k++) { const y = y0 + (y1 - y0) * k / m; for (let z = z0, r = 0; z < z1 - 0.1; z += 0.55, r++) { const yy = y + (r % 2 ? 0.25 : 0); if (yy >= y1) continue; const A = ip(x1, yy, z), B = ip(x1, yy, Math.min(z1, z + 0.55)); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); } }
    ctx.stroke(); }
  if (post && a > 0.95) { const c = 0.06; ibox(x0 - c, y0 - c, z1, x1 + c, y1 + c, z1 + 0.14, [150, 144, 166], { lw }); }
}
const DGTOR = [[2, 2], [8, 2], [14, 2], [18, 4], [4, 6], [12, 6], [16, 8], [2, 10], [8, 12], [14, 12], [18, 12], [4, 14], [10, 16], [16, 16], [6, 18], [12, 18], [18, 18]];   // fire bowls on posts (block i, j)
function dgLairBox() { const X = DGMZ.X, Y = DGMZ.Y; return [X[9][0], Y[9][0], X[11][1], Y[11][1]]; }
function dgLabRoom(t) {
  const b = clamp(sv('lbB', 0)); if (b <= 0.001) { dgLabGhost(t); return; }
  const L = DGL, R = DGHR, X = DGMZ.X, Y = DGMZ.Y, clipW = dgLabClip(), clipS = dgScreen(clipW), dig = clamp(b / 0.3), bld = clamp((b - 0.3) / 0.6), tor = clamp((b - 0.9) / 0.1) * clamp(sv('lbT', 1)), lw = Math.max(0.4, IS * 0.02), red = clamp(sv('lbRed', 0)), carve = clamp(sv('lbCarve', 0)), h = L.wh;
  const LB = dgLairBox(), lc = [(LB[0] + LB[2]) / 2, (LB[1] + LB[3]) / 2], cw = Y[8][1];                                       // the lair and its back wall (where the dragon is carved)
  ctx.save(); ipath(clipS); ctx.clip();
  if (dig < 0.999) { const c = ip(L.x1 - 1, -1.5, L.zf + 1.5), R0 = IS * 62 * eo3(dig) + 2; ctx.beginPath(); ctx.arc(c[0], c[1], R0, 0, 7); ctx.clip(); }
  ctx.fillStyle = '#0b0a12'; ctx.fillRect(0, 0, vw, vh);
  const ww = eo3(clamp(bld * 1.4));
  dgPY(L.y0, () => { dgRaw(L.x0, L.x1, L.zf, L.zc, 7601); if (bld > 0) dgBricks(L.x0, L.x1, L.zf, lerp(L.zf, L.zc, ww), 1.0, 0.55, 7611, [92, 90, 120], 0.8);
    const g = ctx.createLinearGradient(0, L.zf + 2.5, 0, L.zc); g.addColorStop(0, 'rgba(4,5,12,0)'); g.addColorStop(1, 'rgba(4,5,12,0.55)'); ctx.fillStyle = g; ctx.fillRect(L.x0, L.zf + 2.5, L.x1 - L.x0, L.zc - L.zf - 2.5); });
  dgPX(L.x0, () => { dgRaw(L.y0, 0, L.zf, L.zc, 7621); if (bld > 0) dgBricks(L.y0, 0, L.zf, lerp(L.zf, L.zc, ww), 1.0, 0.55, 7631, [86, 84, 114], 0.66);
    const g = ctx.createLinearGradient(0, L.zf + 2.5, 0, L.zc); g.addColorStop(0, 'rgba(4,5,12,0)'); g.addColorStop(1, 'rgba(4,5,12,0.5)'); ctx.fillStyle = g; ctx.fillRect(L.y0, L.zf + 2.5, -L.y0, L.zc - L.zf - 2.5); });
  dgPY(L.py0, () => { dgRaw(L.x1, L.px1, L.zf, L.zf + L.ph, 7641); if (bld > 0) dgBricks(L.x1, L.px1, L.zf, L.zf + L.ph, 0.9, 0.5, 7651, [100, 98, 126], 0.84); });       // the passage from the tunnel
  line([ip(L.x0, L.y0, L.zf), ip(L.x0, L.y0, L.zc)], 'rgba(6,8,16,0.7)', Math.max(0.6, IS * 0.05));
  dgPZ(L.zf, () => { ctx.fillStyle = '#26222e'; ctx.fillRect(L.x0, L.y0, L.x1 - L.x0, -L.y0); ctx.fillRect(L.x1, L.py0, L.px1 - L.x1, -L.py0);
    if (bld > 0.05) for (let j = 0, y = L.y0; y < -0.05; j++, y += 1.05) for (let i = 0, x = L.x0 - (j % 2) * 0.5; x < L.px1; i++, x += 1.05) { if (x > L.x1 && y < L.py0) continue; const a = Math.max(x, L.x0), c = Math.min(x + 1.05, L.px1); if (c - a < 0.1) continue; ctx.fillStyle = rgbk([112, 106, 128], 0.84 + 0.22 * hash(i * 37 + j, 7661)); ctx.fillRect(a + 0.04, y + 0.04, c - a - 0.08, Math.min(1.05, -y) - 0.08); }
    if (bld > 0.6) for (let i = 0; i < 110; i++) { const x = lerp(LB[0] + 0.3, LB[2] - 0.3, hash(i, 7671)), y = lerp(LB[1] + 0.3, LB[3] - 0.3, hash(i, 7672)), an = hash(i, 7673) * PI; ctx.strokeStyle = rgbk([200, 168, 90], 0.6 + 0.4 * hash(i, 7674)); ctx.lineWidth = 0.05; ctx.beginPath(); ctx.moveTo(x - Math.cos(an) * 0.3, y - Math.sin(an) * 0.3); ctx.lineTo(x + Math.cos(an) * 0.3, y + Math.sin(an) * 0.3); ctx.stroke(); } });     // the lair: straw
  if (sv('hMoved', 0) > 0.5) { const Hq = dgScreen([[R.hx0, -R.sw - 0.1, L.zf], [R.hx1, -R.sw - 0.1, L.zf], [R.hx1, 0, L.zf], [R.hx0, 0, L.zf]]);           // the stairwell, the way out: down to the Heart
    ctx.save(); ipath(Hq); ctx.fillStyle = '#07060c'; ctx.fill(); ctx.clip(); for (let k = 0; k < 4; k++) ibox(R.hx0 + k * R.run, -R.sw, L.zf - 3, R.hx0 + (k + 1) * R.run, 0, L.zf - (k + 1) * R.rise, [146, 140, 156], { lw, noL: true });
    const g = ctx.createLinearGradient(0, Hq[0][1], 0, Hq[2][1]); g.addColorStop(0, 'rgba(255,60,70,0.05)'); g.addColorStop(1, `rgba(255,60,70,${0.32 * clamp(sv('dgHeart', 1))})`); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, vh); ctx.restore();
    ipath(Hq); ctx.strokeStyle = 'rgba(8,10,20,0.75)'; ctx.lineWidth = lw; ctx.stroke(); }
  const items = [], add = (k, fn) => items.push({ k, fn });
  if (bld > 0.05) for (const B of DGMZ.B) { const d = (B.y0 - L.y0) / -L.y0 * 0.55 + (B.x0 - L.x0) / (L.x1 - L.x0) * 0.2, a = eo3(clamp((bld - 0.05 - d * 0.7) / 0.3));              // they rise from the back
    if (a <= 0.01) continue; const k = (B.x0 + B.x1) / 2 + (B.y0 + B.y1) / 2;
    add(k, () => dgLabWall(B.x0, B.y0, B.x1, B.y1, L.zf, B.post ? h + 0.12 : h, B.post, a, B.i * 31 + B.j));
    if (B.j === 8 && B.i === 11 && carve > 0.01 && bld > 0.9 && typeof DGFORMS !== 'undefined') add(k + 0.01, () => dgPY(cw, () => { ctx.save(); ctx.globalAlpha *= 0.9 * carve; ctx.translate(lc[0] + 0.3, L.zf + 0.4); ctx.scale(0.36, 0.36); ctx.lineCap = 'round'; ctx.lineJoin = 'round';     // a dragon, carved long ago on the back wall of the lair (the hidden clue)
      const F = DGFORMS[5], draw = (dx, dy, col, grow) => { ctx.save(); ctx.translate(dx, dy); ctx.fillStyle = ctx.strokeStyle = col; for (const p of F.P) { ctx.beginPath(); if (p[0] === 'E') { ctx.ellipse(p[1], p[2], p[3] + grow, p[4] + grow, -(p[5] || 0), 0, 2 * PI); ctx.fill(); } else if (p[0] === 'C') { ctx.moveTo(p[1], p[2]); ctx.lineTo(p[3], p[4]); ctx.lineWidth = p[5] + grow * 2; ctx.stroke(); } else { p[1].forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.closePath(); ctx.fill(); ctx.lineWidth = 0.06 + grow * 2; ctx.stroke(); } } ctx.restore(); };
      draw(0.06, 0.06, 'rgba(255,214,150,0.55)', 0.05); draw(-0.05, -0.05, 'rgba(10,8,18,0.8)', 0.04); draw(0, 0, 'rgba(70,52,64,0.95)', 0); ctx.restore(); })); }
  const bz = [LB[0] + 1.0, LB[1] + 1.1];
  if (bld > 0.6) { add(bz[0] + bz[1] - 0.3, () => dgBrazier(bz[0], bz[1], t, 7700, L.zf, Math.max(0.7, red), [clipS], 1.15));
    for (const [x, y, sd] of [[LB[0] + 2.6, LB[1] + 0.9, 1], [LB[0] + 0.9, LB[1] + 3.0, 2], [LB[2] - 0.9, LB[1] + 1.4, 3]]) add(x + y - 0.4, () => dgBonePile([x, y, L.zf], 0.9, 7710 + sd * 17)); }
  if (tor > 0.01) for (const [i, j] of DGTOR) { const x = (X[i][0] + X[i][1]) / 2, y = (Y[j][0] + Y[j][1]) / 2, z = L.zf + h + 0.12 + 0.14; add(x + y + 0.05, () => { const q = ip(x, y, z); ctx.beginPath(); ctx.ellipse(q[0], q[1], IS * 0.2, IS * 0.1, 0, 0, PI); ctx.lineTo(q[0] - IS * 0.2, q[1]); ctx.fillStyle = '#26222c'; ctx.fill(); ctx.strokeStyle = DGINK; ctx.lineWidth = Math.max(0.4, IS * 0.015); ctx.stroke(); dgFlame([q[0], q[1] + IS * 0.02], IS * 0.55, t, 7800 + i * 7 + j, tor, [clipS]); }); }
  if (typeof dgActors === 'function') for (const a of dgActors('lab', t)) items.push(a);
  items.sort((a, b) => a.k - b.k); for (const it of items) it.fn();
  if (sv('lbDust', 0) > 0.01 || dig < 0.999 || (bld > 0 && bld < 0.999)) { const dd = Math.max(clamp(sv('lbDust', 0)), dig < 0.999 || bld < 0.999 ? 1 : 0); for (let i = 0; i < 110; i++) { const u = (t * 0.5 + hash(i, 7901)) % 1, q = ip(L.x0 + (L.x1 - L.x0) * hash(i, 7902), L.y0 * hash(i, 7903), L.zf + 0.4 + 4 * hash(i, 7904) + 1.5 * u); ctx.beginPath(); ctx.arc(q[0], q[1], IS * (0.06 + 0.1 * u), 0, 7); ctx.fillStyle = `rgba(180,170,170,${0.32 * (1 - u) * dd})`; ctx.fill(); } }
  ctx.restore();
  const amb = clamp(dig * 1.5) * (1 - tor), mx = (L.x0 + L.x1) / 2, my = L.y0 / 2;
  if (amb > 0.01) { for (const [x, y, r, k] of [[L.x1 - 3, -2, 13, 0.8], [mx, my, 30, 0.85], [L.x0 + 6, -5, 18, 0.6], [L.x1 - 6, L.y0 + 6, 18, 0.6], [L.x0 + 6, L.y0 + 6, 16, 0.5], [(L.x1 + L.px1) / 2, -1.5, 14, 0.7]]) dgLight(ip(x, y, L.zf + 2.5), IS * r, [255, 192, 136], k * amb, [clipS]); }
  if (tor > 0.01) { dgLight(ip(mx, my, L.zf + 3), IS * 30, [255, 184, 126], 0.42 * tor, [clipS]); dgLight(ip(L.x1 - 4, -1.5, L.zf + 1.5), IS * 11, [200, 190, 255], 0.3 * tor, [clipS]); dgLight(ip((L.x1 + L.px1) / 2, -1.5, L.zf + 1.6), IS * 14, [255, 190, 130], 0.45 * tor, [clipS]);
    for (const [i, j] of DGTOR) { const x = (X[i][0] + X[i][1]) / 2, y = (Y[j][0] + Y[j][1]) / 2; dgLight(ip(x, y, L.zf + h + 0.5), IS * 6.2, [255, 170, 96], 0.66 * tor, [clipS]); } }
  if (bld > 0.6) { dgLight(ip(bz[0] + 0.4, bz[1] + 0.6, L.zf + 1.2), IS * (6 + 5 * red), [255, 90, 60], (0.6 + 0.6 * red) * Math.max(0.5, tor), [clipS]);
    if (carve > 0.01) dgLight(ip(lc[0] + 0.6, cw + 0.6, L.zf + 1.3), IS * 5, [255, 170, 110], 0.95 * carve, [clipS]); }
  if (sv('hMoved', 0) > 0.5) dgLight(ip(R.hx0 + 1, -1, L.zf + 0.3), IS * 4, [255, 60, 70], 0.55 * clamp(sv('dgHeart', 1)), [clipS]);
  ipath(clipS); ctx.strokeStyle = 'rgba(8,10,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.lineJoin = 'round'; ctx.stroke();
}
// ---------------------------------------------------------------- the chamber of the Heart, under the maze: the stairs down along the cut, the altar, the chains, the Heart, Zero's straw bed, a nest of embers for the egg
function dgHeartRoom(t) {
  if (sv('lbB', 0) <= 0.001 || sv('hMoved', 0) < 0.5) return;
  const R = DGHR, L = DGL, clipW = dgHrtClip(), clipS = dgScreen(clipW), lw = Math.max(0.4, IS * 0.02), H = dgHeartState(t), [hx, hy] = DGHC, zf = R.zf, bld = clamp((sv('lbB', 0) - 0.3) / 0.6);
  const rv = clamp((sv('lbB', 0) - 0.1) / 0.35); if (rv <= 0.001) return;
  ctx.save(); ipath(clipS); ctx.clip(); if (rv < 0.999) { const c = ip(R.xb, -1.2, zf + 1.5), R0 = IS * 26 * eo3(rv) + 2; ctx.beginPath(); ctx.arc(c[0], c[1], R0, 0, 7); ctx.clip(); } ctx.fillStyle = '#0b0a12'; ctx.fillRect(0, 0, vw, vh);
  dgPY(R.y0, () => { dgBricks(R.x0, R.x1, zf, R.zc, 0.95, 0.5, 8701, [110, 100, 128], 0.8); const g = ctx.createLinearGradient(0, zf + 3, 0, R.zc); g.addColorStop(0, 'rgba(4,5,12,0)'); g.addColorStop(1, 'rgba(4,5,12,0.5)'); ctx.fillStyle = g; ctx.fillRect(R.x0, zf + 3, R.x1 - R.x0, R.zc - zf - 3);
    for (const x of [hx - 3.6, hx + 3.6]) { ctx.beginPath(); ctx.moveTo(x - 0.75, zf); ctx.lineTo(x - 0.75, zf + 3.2); ctx.arc(x, zf + 3.2, 0.75, PI, 0, true); ctx.lineTo(x + 0.75, zf); ctx.closePath(); ctx.fillStyle = 'rgba(14,12,24,0.35)'; ctx.fill(); ctx.strokeStyle = rgbk([160, 150, 176], 0.7); ctx.lineWidth = 0.09; ctx.stroke(); } });
  dgPX(R.x0, () => { dgBricks(R.y0, 0, zf, R.zc, 0.95, 0.5, 8711, [100, 92, 120], 0.66); });
  line([ip(R.x0, R.y0, zf), ip(R.x0, R.y0, R.zc)], 'rgba(6,8,16,0.7)', Math.max(0.6, IS * 0.05));
  dgPZ(zf, () => { ctx.fillStyle = rgbk([60, 54, 70], 1); ctx.fillRect(R.x0, R.y0, R.x1 - R.x0, -R.y0); for (let j = 0, y = R.y0; y < -0.05; j++, y += 0.9) for (let i = 0, x = R.x0 - (j % 2) * 0.45; x < R.x1; i++, x += 0.9) { const a = Math.max(x, R.x0), c = Math.min(x + 0.9, R.x1); if (c - a < 0.1) continue; ctx.fillStyle = rgbk([128, 112, 132], 0.8 + 0.22 * hash(i * 41 + j, 8721)); ctx.fillRect(a + 0.04, y + 0.04, c - a - 0.08, Math.min(0.9, -y) - 0.08); } });
  const items = [], add = (k, fn) => items.push({ k, fn });
  for (let k = 0; k < R.n - 1; k++) { const x0 = R.hx0 + k * R.run, x1 = x0 + R.run, z1 = L.zf - (k + 1) * R.rise; add((x0 + x1) / 2 - R.sw / 2, () => ibox(x0, -R.sw, zf, x1, 0, z1, [146, 140, 156], { lw, noL: true })); }      // the stairs, from the maze down to the Heart
  add(hx + hy - 1.6, () => { icyl(hx, hy, zf, 1.3, 0.22, [118, 110, 130], { lw }); icyl(hx, hy, zf + 0.22, 0.85, 0.45, [140, 132, 150], { lw, top: rgbk([88, 60, 84], 1) }); });
  add(hx + hy - 0.4, () => { dgChain([H.c[0], H.c[1], H.c[2] + 1.05], [hx - 3.6, R.y0 + 0.05, zf + 6.4], 0.35, t, 1); dgChain([H.c[0], H.c[1], H.c[2] + 1.05], [hx + 3.6, R.y0 + 0.05, zf + 6.4], 0.35, t, 2); dgChain([H.c[0], H.c[1], H.c[2] - 0.95], [hx - 1.6, hy - 1.7, zf + 0.04], 0.3, t, 3); dgShards(t, false); });
  add(hx + hy, () => { const fz = clamp((R.zc - 0.4 - H.c[2]) / 1.6); if (fz <= 0.01) return; const o = ST.dgHeart; ST.dgHeart = clamp(sv('dgHeart', 1)) * fz; dgHeartCrystal(t, [clipS]); if (o === undefined) delete ST.dgHeart; else ST.dgHeart = o; });   // its light waits until it comes down into the chamber
  add(hx + hy + 0.4, () => { dgShards(t, true); dgChain([H.c[0], H.c[1], H.c[2] - 0.95], [hx + 1.7, hy - 1.2, zf + 0.04], 0.3, t, 4); dgChain([H.c[0], H.c[1], H.c[2] - 0.95], [hx - 1.4, hy + 1.6, zf + 0.04], 0.3, t, 5); });
  const bx = -53.6, by = -5.0; add(bx + by - 1, () => { const c = ip(bx, by, zf), rx = 0.75 * IRS * IS; ctx.beginPath(); ctx.ellipse(c[0], c[1], rx, rx * 0.577, 0, 0, 2 * PI); ctx.fillStyle = '#b89a52'; ctx.fill(); ctx.strokeStyle = 'rgba(8,10,20,0.6)'; ctx.lineWidth = lw; ctx.stroke();
    ctx.strokeStyle = 'rgba(96,74,36,0.8)'; ctx.lineWidth = Math.max(0.4, IS * 0.02); for (let i = 0; i < 26; i++) { const a = hash(i, 3851) * 6.3, r = hash(i, 3852) * 0.66, q = ip(bx + Math.cos(a) * r, by + Math.sin(a) * r, zf + 0.02); ctx.beginPath(); ctx.moveTo(q[0], q[1]); ctx.lineTo(q[0] + Math.cos(i) * IS * 0.2, q[1] + Math.sin(i) * IS * 0.08); ctx.stroke(); } });            // Zero's straw bed
  const nst = clamp(sv('egNest', 0)) * Math.max(clamp(sv('egA', 1)), sv('htB', 0) > 0.45 ? 1 : 0); if (ST.egP && nst > 0.01) { const E = ST.egP; add(E[0] + E[1] - 1.2, () => { const c = ip(E[0], E[1], E[2]), rx = 0.95 * IRS * IS * nst; ctx.beginPath(); ctx.ellipse(c[0], c[1], rx, rx * 0.577, 0, 0, 2 * PI); ctx.fillStyle = '#2a1c18'; ctx.fill();          // a nest of embers
    for (let i = 0; i < 22; i++) { const a = hash(i, 8601) * 6.3, r = 0.35 + 0.55 * hash(i, 8602), q = ip(E[0] + Math.cos(a) * r, E[1] + Math.sin(a) * r, E[2] + 0.04), g = 0.6 + 0.4 * Math.sin(t * 3 + i); ctx.beginPath(); ctx.ellipse(q[0], q[1], IS * 0.12, IS * 0.07, 0, 0, 7); ctx.fillStyle = `rgb(${200 + 55 * g | 0},${80 + 60 * g | 0},30)`; ctx.fill(); }
    dgLight(ip(E[0], E[1], E[2] + 0.4), IS * 3.6, [255, 130, 60], 0.7 * nst, [clipS]); }); }
  for (const [x, y, sd] of [[-58.6, -5.4, 1], [-44.2, -1.0, 2]]) add(x + y - 0.3, () => dgBrazier(x, y, t, 8740 + sd, zf, 1, [clipS], 0.9));
  if (typeof dgActors === 'function') for (const a of dgActors('hrt', t)) items.push(a);
  items.sort((a, b) => a.k - b.k); for (const it of items) it.fn();
  ctx.restore();
  dgLight(ip(-58.6, -4.6, zf + 1.6), IS * 7, [255, 186, 120], 0.6, [clipS]); dgLight(ip(-44.6, -1.4, zf + 1.6), IS * 7, [255, 186, 120], 0.6, [clipS]); dgLight(ip(-58, -1.2, zf + 2.5), IS * 9, [255, 200, 160], 0.35, [clipS]);
  dgEmit(() => { ctx.save(); ipath(clipS); ctx.clip(); ctx.globalCompositeOperation = 'lighter';                                             // the circle of runes and the beam under the Heart
    const c = ip(hx, hy, zf + 0.01), a = (0.22 + 0.7 * H.b) * H.on * clamp(1 - sv('hDz', 0) / 5) * rv; for (const [r, w] of [[1.95, 0.05], [1.62, 0.025]]) { ctx.beginPath(); ctx.ellipse(c[0], c[1], r * IRS * IS, r * IRS * IS * 0.577, 0, 0, 2 * PI); ctx.strokeStyle = `rgba(255,70,84,${a})`; ctx.lineWidth = Math.max(0.6, IS * w); ctx.stroke(); }
    for (let i = 0; i < 10; i++) { const an = i / 10 * 2 * PI + 0.2, q = ip(hx + Math.cos(an) * 1.79, hy + Math.sin(an) * 1.79, zf + 0.01), s2 = IS * 0.1; ctx.strokeStyle = `rgba(255,96,104,${a})`; ctx.lineWidth = Math.max(0.5, IS * 0.02); ctx.beginPath(); const h1 = hash(i, 3911), h2 = hash(i, 3912); ctx.moveTo(q[0] - s2, q[1] - s2 * 0.3 * h1); ctx.lineTo(q[0] + s2 * (h2 - 0.3), q[1] - s2 * 0.6); ctx.lineTo(q[0] + s2, q[1] + s2 * 0.3 * h2); ctx.stroke(); }
    const b0 = ip(hx, hy, zf + 0.67), b1 = ip(H.c[0], H.c[1], H.c[2] - 1.0), bw = IS * 0.5, g = ctx.createLinearGradient(0, b0[1], 0, b1[1]); g.addColorStop(0, `rgba(255,80,96,${(0.3 + 0.3 * H.b) * H.on * clamp(1 - sv('hDz', 0) / 5) * rv})`); g.addColorStop(1, 'rgba(255,80,96,0.02)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(b0[0] - bw, b0[1]); ctx.lineTo(b0[0] + bw, b0[1]); ctx.lineTo(b1[0] + bw * 0.25, b1[1]); ctx.lineTo(b1[0] - bw * 0.25, b1[1]); ctx.closePath(); ctx.fill(); ctx.restore(); });
  ipath(clipS); ctx.strokeStyle = 'rgba(8,10,20,0.85)'; ctx.lineWidth = Math.max(0.5, IS * 0.032); ctx.lineJoin = 'round'; ctx.stroke(); void bld;
}
// a wall of stones across the tunnel, just after the door of the labyrinth: the only way down is through the maze
function dgTunWall(u, a0, t) {
  const H = DGK.sp, P = dgPathAt(u).P, an = Math.atan2(P[1] + H.a, P[0] + H.a), R = H.R, rt = H.r, w = Math.sqrt(rt * rt - (rt * 0.5) ** 2), zc = P[2] + rt * 0.5, th = 0.32, e = eOutBack(clamp(a0), 1.2);
  const sec = []; sec.push([R - w, P[2]], [R + w, P[2]]); for (let k = 0; k <= 16; k++) { const q = -PI / 6 + k / 16 * (PI + PI / 3); sec.push([R + Math.cos(q) * rt, zc + Math.sin(q) * rt]); }
  const W3 = (r, z, d) => { const x = -H.a + Math.cos(an) * r - Math.sin(an) * d, y = -H.a + Math.sin(an) * r + Math.cos(an) * d; return [x, y, P[2] + (z - P[2]) * e]; };
  const A = sec.map(([r, z]) => W3(r, z, -th)), B = sec.map(([r, z]) => W3(r, z, th)), dA = A.reduce((m, q) => m + q[0] + q[1] + q[2], 0), dB = B.reduce((m, q) => m + q[0] + q[1] + q[2], 0), [F, N] = dA < dB ? [A, B] : [B, A];
  ipath(F.map(q => ip(...q))); ctx.fillStyle = '#4a4660'; ctx.fill();
  const sides = []; for (let k = 0; k < F.length; k++) { const k2 = (k + 1) % F.length, d = F[k][0] + F[k][1] + F[k][2] + F[k2][0] + F[k2][1] + F[k2][2]; sides.push({ d, q: [F[k], F[k2], N[k2], N[k]] }); }
  sides.sort((x, y) => x.d - y.d); for (const sd of sides) { ipath(sd.q.map(q => ip(...q))); ctx.fillStyle = '#76685e'; ctx.fill(); ctx.strokeStyle = 'rgba(10,10,20,0.5)'; ctx.lineWidth = Math.max(0.3, IS * 0.015); ctx.stroke(); }
  const NS = N.map(q => ip(...q)); ipath(NS); ctx.fillStyle = '#9a8a7c'; ctx.fill(); ctx.save(); ipath(NS); ctx.clip(); ctx.strokeStyle = 'rgba(30,28,46,0.55)'; ctx.lineWidth = Math.max(0.4, IS * 0.03);
  for (let z = P[2] + 0.5, row = 0; z < P[2] + 6; z += 0.5, row++) { const off = row % 2 ? 0.45 : 0; const a = ip(...W3(R - 4, z, th * Math.sign(dB - dA))), b = ip(...W3(R + 4, z, th * Math.sign(dB - dA))); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
    for (let r = R - 3.6 + off; r < R + 3.6; r += 0.9) { const c = ip(...W3(r, z, th * Math.sign(dB - dA))), d = ip(...W3(r, z + 0.5, th * Math.sign(dB - dA))); ctx.beginPath(); ctx.moveTo(c[0], c[1]); ctx.lineTo(d[0], d[1]); ctx.stroke(); } }
  ctx.restore(); ipath(NS); ctx.strokeStyle = 'rgba(8,8,18,0.8)'; ctx.lineWidth = Math.max(0.5, IS * 0.03); ctx.stroke();
}
// ---------------------------------------------------------------- the Minotaur (3.4 m, horns to 4 m), facing +x; o: rise walk run roar swing ph eye steam a k sniff
function dgMinotaur(P, o) {
  o = o || {}; const evs = o.ev ?? evOn('evMn'), f = o.f || 1, t = o.t || 0, k = (o.k || 1) * (evs ? 1 + 0.26 * (o.ev ?? evPop('evMn')) : 1), a = clamp(o.a ?? 1), rise = clamp(o.rise ?? 1), walk = clamp(o.walk || 0), run = clamp(o.run || 0), roar = clamp(o.roar || 0), sw = clamp(o.swing || 0), ph = o.ph ?? t * 5.5, eye = clamp(o.eye ?? 1), sniff = clamp(o.sniff || 0); if (a <= 0.01) return null;
  dgShadow(P, 0.95 * k, 0.45 * a);
  const mv = Math.max(walk, run), bob = Math.abs(Math.sin(ph)) * 0.08 * mv, crouch = 0.95 * (1 - eo3(rise)), lean = 0.22 * run + 0.06 * walk - 0.12 * roar + 0.18 * (1 - rise), FUR = evs ? '#3a2732' : '#5b3a2a', FURD = evs ? '#22161f' : '#3e271c', FURL = evs ? '#5a3844' : '#86593c', MUZ = evs ? '#6e4a50' : '#a37a5a', HORN = evs ? '#ffb04a' : '#eadcc0';
  let eyeP = null, nose = null, axe = null, hnA = null, hnB = null, axB = null, lava = null;
  const p = dgIn(P, f, k, () => {
    ctx.globalAlpha *= a; const legs = (side) => { const s = side ? 1 : -1, sw2 = Math.sin(ph + (side ? 0 : PI)) * (0.32 * walk + 0.55 * run), lift = Math.max(0, Math.cos(ph + (side ? 0 : PI))) * (0.12 * walk + 0.22 * run), hx = side ? 0.12 : -0.18, hy = -1.55 + crouch;
      const sc = (1.55 - crouch) / 1.55, col = side ? FUR : FURD; ctx.save(); ctx.translate(hx, hy); ctx.rotate(sw2 * 0.5); ctx.scale(1, sc);
      const K = [0.16, 0.6], H = [-0.1, 1.08], F = [0.0, 1.45 - lift / sc], Hf = [0.06, 1.55 - lift / sc]; dgLimb(0, 0, K[0], K[1], 0.44, col); dgLimb(K[0], K[1], H[0], H[1], 0.3, col); dgLimb(H[0], H[1], F[0], F[1], 0.2, col);
      ctx.beginPath(); ctx.moveTo(F[0] - 0.14, F[1] - 0.04); ctx.lineTo(F[0] + 0.2, F[1] - 0.04); ctx.lineTo(Hf[0] + 0.2, Hf[1]); ctx.lineTo(Hf[0] - 0.16, Hf[1]); ctx.closePath(); dgBlobF('#2a201c', 0.03); ctx.beginPath(); ctx.moveTo(Hf[0] + 0.03, F[1] - 0.02); ctx.lineTo(Hf[0] + 0.03, Hf[1]); ctx.strokeStyle = '#6a5a50'; ctx.lineWidth = 0.025; ctx.stroke();
      ctx.beginPath(); ctx.ellipse(F[0] + 0.02, F[1] - 0.1, 0.16, 0.08, 0, 0, 2 * PI); ctx.fillStyle = side ? FURD : '#2e1d15'; ctx.fill(); ctx.restore(); };
    ctx.translate(0, -bob);
    legs(0);                                                                                                       // the far leg
    ctx.save(); ctx.translate(0, crouch); ctx.translate(0, -1.55); ctx.rotate(lean); ctx.translate(0, 1.55);
    const tw = Math.sin(t * 2.3) * 0.15; ctx.beginPath(); ctx.moveTo(-0.42, -1.6); ctx.quadraticCurveTo(-0.85, -1.3 + tw, -0.78, -0.82); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.12; ctx.stroke(); ctx.strokeStyle = FURD; ctx.lineWidth = 0.07; ctx.stroke();   // tail
    ctx.beginPath(); ctx.ellipse(-0.78, -0.74, 0.08, 0.15, 0.2, 0, 2 * PI); dgBlobF('#1e1410', 0.02);
    const ang = sw < 0.35 ? lerp(2.45 - 0.5 * run, -0.75, Math.sin(clamp(sw / 0.35) * PI / 2)) : lerp(-0.75, 2.3, eo3(clamp((sw - 0.35) / 0.3)));                                    // the axe angle (0 = up)
    const fs = [-0.48, -2.66], fe = [-0.62 + 0.1 * run, -2.08], fh = [-0.42 + 0.2 * run, -1.72];                                                             // far arm
    dgLimb(fs[0], fs[1], fe[0], fe[1], 0.32, FURD); dgLimb(fe[0], fe[1], fh[0], fh[1], 0.28, FURD); ctx.beginPath(); ctx.arc(fh[0], fh[1], 0.13, 0, 7); dgBlobF(FURD, 0.025);
    ctx.beginPath(); ctx.ellipse(-0.18, -2.88, 0.55, 0.36, 0.25, 0, 2 * PI); dgBlobF(FURD, 0.03);                                                         // the hump
    ctx.beginPath(); ctx.moveTo(-0.38, -1.6); ctx.quadraticCurveTo(-0.62, -2.2, -0.62, -2.62); ctx.quadraticCurveTo(-0.3, -3.0, 0.32, -2.92); ctx.quadraticCurveTo(0.78, -2.78, 0.72, -2.4); ctx.quadraticCurveTo(0.52, -1.9, 0.4, -1.6); ctx.closePath(); dgBlobF(FUR, 0.035);   // torso
    ctx.beginPath(); ctx.moveTo(0.05, -2.7); ctx.quadraticCurveTo(0.52, -2.74, 0.62, -2.42); ctx.quadraticCurveTo(0.56, -2.18, 0.2, -2.2); ctx.quadraticCurveTo(0.02, -2.36, 0.05, -2.7); ctx.closePath(); ctx.fillStyle = FURL; ctx.fill();            // chest
    ctx.strokeStyle = 'rgba(40,24,16,0.6)'; ctx.lineWidth = 0.025; ctx.beginPath(); ctx.moveTo(0.22, -2.12); ctx.lineTo(0.3, -1.72); ctx.moveTo(0.1, -2.0); ctx.quadraticCurveTo(0.26, -1.96, 0.42, -2.02); ctx.moveTo(0.08, -1.84); ctx.quadraticCurveTo(0.26, -1.8, 0.4, -1.86); ctx.stroke();
    if (evs) { ctx.lineCap = 'round'; for (const [w_, c_] of [[0.09, '#c2280e'], [0.045, '#ffc23a']]) { ctx.strokeStyle = c_; ctx.lineWidth = w_; ctx.beginPath(); ctx.moveTo(0.3, -2.78); ctx.lineTo(0.16, -2.5); ctx.lineTo(0.34, -2.28); ctx.lineTo(0.2, -1.96); ctx.lineTo(0.3, -1.76); ctx.moveTo(0.16, -2.5); ctx.lineTo(-0.14, -2.36); ctx.lineTo(-0.3, -2.06); ctx.moveTo(0.34, -2.28); ctx.lineTo(0.56, -2.18); ctx.moveTo(-0.14, -2.36); ctx.lineTo(-0.42, -2.52); ctx.stroke(); } }      // Day 24: lava under the hide
    ctx.beginPath(); ctx.moveTo(-0.44, -1.7); ctx.lineTo(0.46, -1.7); ctx.lineTo(0.44, -1.56); ctx.lineTo(-0.42, -1.56); ctx.closePath(); dgBlobF('#3a2a20', 0.025);   // belt, skull buckle, loincloth
    for (const x of [-0.3, -0.1, 0.36]) { ctx.beginPath(); ctx.arc(x, -1.63, 0.025, 0, 7); ctx.fillStyle = '#b8b0a0'; ctx.fill(); }
    ctx.beginPath(); ctx.moveTo(0.02, -1.56); ctx.lineTo(0.36, -1.56); ctx.lineTo(0.3, -1.06 + 0.04 * Math.sin(ph)); ctx.lineTo(0.08, -1.08 + 0.04 * Math.sin(ph)); ctx.closePath(); dgBlobF('#6a1e22', 0.025);
    ctx.beginPath(); ctx.ellipse(0.17, -1.63, 0.07, 0.065, 0, 0, 2 * PI); dgBlobF('#e8e0c8', 0.018); ctx.fillStyle = '#1a1210'; for (const dx of [0.145, 0.195]) { ctx.beginPath(); ctx.arc(dx, -1.64, 0.014, 0, 7); ctx.fill(); }
    ctx.save(); ctx.restore();
    // head: neck to the right, the skull of a bull, the horns
    const ht = -0.42 * roar + 0.38 * (1 - rise) + 0.18 * run - 0.12 * sniff * Math.sin(t * 9); ctx.save(); ctx.translate(0.36, -2.8); ctx.rotate(ht);
    ctx.scale(1.28, 1.28);
    const horn = (dx, dy, far) => { ctx.beginPath(); ctx.moveTo(dx - 0.13, dy + 0.04); ctx.bezierCurveTo(dx - 0.5, dy - 0.1, dx - 0.42, dy - 0.62, dx + 0.12, dy - 0.74); ctx.bezierCurveTo(dx - 0.22, dy - 0.56, dx - 0.2, dy - 0.16, dx + 0.12, dy - 0.04); ctx.closePath(); dgBlobF(far ? '#b9ab8f' : HORN, 0.028);
      ctx.beginPath(); ctx.moveTo(dx - 0.12, dy - 0.62); ctx.quadraticCurveTo(dx - 0.02, dy - 0.72, dx + 0.12, dy - 0.74); ctx.quadraticCurveTo(dx - 0.04, dy - 0.64, dx - 0.08, dy - 0.56); ctx.closePath(); ctx.fillStyle = '#3a2e24'; ctx.fill();
      ctx.strokeStyle = 'rgba(120,100,70,0.5)'; ctx.lineWidth = 0.018; for (const v of [0.25, 0.45]) { ctx.beginPath(); ctx.moveTo(dx - 0.34 + v * 0.1, dy - 0.12 - v * 0.5); ctx.lineTo(dx - 0.18 + v * 0.1, dy - 0.1 - v * 0.42); ctx.stroke(); } };
    horn(-0.1, -0.36, true);
    ctx.beginPath(); ctx.ellipse(0.06, -0.22, 0.34, 0.3, -0.2, 0, 2 * PI); dgBlobF(FUR, 0.03);                                                            // skull
    const jaw = 0.42 * roar; ctx.save(); ctx.translate(0.3, -0.08); ctx.rotate(jaw); ctx.beginPath(); ctx.ellipse(0.12, 0.08, 0.22, 0.1, 0.25, 0, 2 * PI); dgBlobF(MUZ, 0.025); ctx.restore();            // lower jaw
    if (roar > 0.05) { ctx.beginPath(); ctx.moveTo(0.3, -0.06); ctx.lineTo(0.56, -0.02); ctx.lineTo(0.3 + Math.cos(jaw) * 0.26, -0.06 + Math.sin(jaw) * 0.26 + 0.02); ctx.closePath(); ctx.fillStyle = '#4a0e14'; ctx.fill(); ctx.fillStyle = '#f2ead8'; for (const u of [0.38, 0.46]) { ctx.beginPath(); ctx.moveTo(u, -0.04); ctx.lineTo(u + 0.03, 0.03); ctx.lineTo(u + 0.06, -0.04); ctx.closePath(); ctx.fill(); } }
    ctx.beginPath(); ctx.ellipse(0.42, -0.12, 0.27, 0.17, 0.22, 0, 2 * PI); dgBlobF(MUZ, 0.03);                                                           // muzzle
    ctx.fillStyle = '#20140e'; for (const [nx, ny] of [[0.6, -0.12], [0.52, -0.08]]) { ctx.beginPath(); ctx.ellipse(nx, ny, 0.04, 0.028, 0.3, 0, 2 * PI); ctx.fill(); }
    ctx.beginPath(); ctx.arc(0.57, -0.02, 0.075, -0.2 * PI, 1.2 * PI); ctx.strokeStyle = DGINK; ctx.lineWidth = 0.05; ctx.stroke(); ctx.strokeStyle = '#f0c03a'; ctx.lineWidth = 0.028; ctx.stroke();                          // the nose ring
    ctx.beginPath(); ctx.moveTo(-0.08, -0.36); ctx.quadraticCurveTo(0.12, -0.44, 0.28, -0.3); ctx.lineTo(0.26, -0.24); ctx.quadraticCurveTo(0.1, -0.32, -0.06, -0.28); ctx.closePath(); ctx.fillStyle = FURD; ctx.fill();                                        // brow
    ctx.beginPath(); ctx.ellipse(0.2, -0.22, 0.055, 0.035, -0.2, 0, 2 * PI); ctx.fillStyle = '#ffdccc'; ctx.fill(); ctx.beginPath(); ctx.arc(0.21, -0.22, 0.022, 0, 7); ctx.fillStyle = '#c01010'; ctx.fill();
    ctx.beginPath(); ctx.moveTo(-0.18, -0.24); ctx.quadraticCurveTo(-0.46, -0.3, -0.52, -0.2); ctx.quadraticCurveTo(-0.38, -0.12, -0.16, -0.14); ctx.closePath(); dgBlobF(FURD, 0.024);                                                         // ear
    horn(0.02, -0.34, false);
    ctx.restore();
    // near arm and the axe
    const wu = sw < 0.35 ? Math.sin(clamp(sw / 0.35) * PI / 2) : 1, wv = sw < 0.35 ? 0 : eo3(clamp((sw - 0.35) / 0.3)), L3 = (r0, r1, r2) => [lerp(lerp(r0[0], r1[0], wu), r2[0], wv), lerp(lerp(r0[1], r1[1], wu), r2[1], wv)];
    const ns = [0.5, -2.62], ne = L3([0.78 + 0.1 * run, -2.06], [0.62, -3.0], [0.95, -2.2]), nh = L3([0.92 + 0.1 * run, -1.74], [0.3, -3.45], [1.15, -1.75]); dgLimb(ns[0], ns[1], ne[0], ne[1], 0.36, FUR); ctx.beginPath(); ctx.roundRect(ne[0] - 0.13, ne[1] + 0.02, 0.24, 0.22, 0.04); dgBlobF('#4a4e5c', 0.025); dgLimb(ne[0], ne[1], nh[0], nh[1], 0.3, FUR);
    ctx.save(); ctx.translate(nh[0], nh[1]); ctx.rotate(ang); dgLimb(0, 0.5, 0, -2.0, 0.09, '#5a3e2a');                                                    // the axe: a long haft, two crescent blades
    for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(0.02 * s, -1.6); ctx.quadraticCurveTo(0.5 * s, -1.66, 0.72 * s, -2.02); ctx.quadraticCurveTo(0.42 * s, -1.84, 0.62 * s, -1.42); ctx.quadraticCurveTo(0.4 * s, -1.38, 0.02 * s, -1.42); ctx.closePath(); dgBlobF('#9aa0ae', 0.03);
      ctx.beginPath(); ctx.moveTo(0.66 * s, -1.98); ctx.quadraticCurveTo(0.46 * s, -1.78, 0.6 * s, -1.46); ctx.strokeStyle = 'rgba(255,255,255,0.7)'; ctx.lineWidth = 0.03; ctx.stroke(); }
    ctx.beginPath(); ctx.arc(0, -1.52, 0.09, 0, 7); dgBlobF('#6a6e7c', 0.022); ctx.restore();
    if (sw > 0.35 && sw < 0.8) { const u = clamp((sw - 0.35) / 0.3); ctx.beginPath(); ctx.arc(nh[0], nh[1], 1.9, -PI / 2 - 0.75, -PI / 2 - 0.75 + 3.05 * u); ctx.strokeStyle = `rgba(255,255,255,${0.45 * (1 - Math.abs(u - 0.5) * 2)})`; ctx.lineWidth = 0.22; ctx.stroke(); }
    ctx.beginPath(); ctx.arc(nh[0], nh[1], 0.14, 0, 7); dgBlobF(FUR, 0.026);
    // where the eyes and the nose are, for the glows (frame of the sprite)
    const R = (x, y, rot, ox, oy) => { x *= 1.28; y *= 1.28; return [ox + x * Math.cos(rot) - y * Math.sin(rot), oy + x * Math.sin(rot) + y * Math.cos(rot)]; };
    const e0 = R(0.21, -0.22, ht, 0.36, -2.8), n0 = R(0.62, -0.1, ht, 0.36, -2.8), lr = (q) => { const c = Math.cos(lean), s = Math.sin(lean), y = q[1] + 1.55; return [q[0] * c - y * s, q[0] * s + y * c - 1.55 + crouch]; };
    eyeP = lr(e0); nose = lr(n0); axe = lr([nh[0], nh[1]]); if (evs) { hnA = lr(R(0.1, -1.0, ht, 0.36, -2.8)); hnB = lr(R(-0.02, -1.02, ht, 0.36, -2.8)); axB = lr([nh[0] + Math.sin(ang) * 1.7, nh[1] - Math.cos(ang) * 1.7]); lava = lr([0.2, -2.3]); }
    ctx.restore();
    legs(1);                                                                                                       // the near leg, in front
  });
  const s = IS * k, W = q => [p[0] + q[0] * s * f, p[1] + (q[1] - bob) * s];
  const E = W(eyeP), N = W(nose), ey = eye * (0.75 + 0.25 * Math.sin(t * 3)) * a;
  if (ey > 0.01) dgEmitC(o.clip, () => { ctx.beginPath(); ctx.arc(E[0], E[1], Math.max(0.8, s * 0.03), 0, 7); ctx.fillStyle = `rgba(255,90,70,${ey})`; ctx.fill(); glow16(E, s * (0.28 + 0.2 * roar), '255,50,40', 0.9 * ey); });
  const st = clamp(o.steam ?? 1) * a; if (st > 0.01) dgEmitC(o.clip, () => { for (let i = 0; i < 2; i++) { const per = 1.6, u = ((t + i * 0.25) % per) / per; if (u > 0.55) continue; const v = u / 0.55, x = N[0] + f * s * (0.15 + 0.55 * v), y = N[1] + s * (0.08 + 0.25 * v) - s * 0.2 * v * v, r = s * (0.06 + 0.2 * v);
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(235,235,245,${0.5 * (1 - v) * st})`); g.addColorStop(1, 'rgba(235,235,245,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); }
    if (roar > 0.2) { for (let i = 0; i < 3; i++) { const u = (t * 2.2 + i / 3) % 1, x = N[0] + f * s * (0.3 + 1.6 * u), y = N[1] + s * 0.05 - s * 0.25 * u, r = s * (0.12 + 0.5 * u); const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(240,240,250,${0.38 * (1 - u) * roar})`); g.addColorStop(1, 'rgba(240,240,250,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); } } });
  if (ey > 0.01) dgLight(E, IS * 2.2 * k, [255, 60, 50], 0.5 * ey, o.lclip);
  if (evs && hnA) { const HA = W(hnA), HB = W(hnB), AB = W(axB), LV = W(lava); dgEmitC(o.clip, () => { fire24(HA, s * 0.34, t, 2711, '255,236,150', '255,96,24', 8, a); fire24(HB, s * 0.28, t, 2721, '255,236,150', '255,96,24', 6, a); fire24(AB, s * 0.62, t, 2731, '255,236,150', '255,90,20', 12, a); glow16(LV, s * 0.8, '255,110,30', 0.45 * a); }); dgLight(HA, IS * 4 * k, [255, 140, 60], 0.8 * a, o.lclip); dgLight(AB, IS * 4 * k, [255, 140, 60], 0.8 * a, o.lclip); }
  return { p, eye: E, nose: N, hand: W(axe) };
}
// ---------------------------------------------------------------- the two forms Zero can take (his vote): shapes as in DGFORMS (x across, y up, metres)
const DGPICK = [
  { name: 'HOBGOBLIN', h: 3.55, rgb: ['255,150,40', '255,206,90'], eye: [[-0.12, 2.14], [0.12, 2.14]], P: [['C', -0.26, 0.12, -0.3, 0.86, 0.32], ['C', 0.26, 0.12, 0.3, 0.86, 0.32], ['E', -0.34, 0.07, 0.24, 0.1], ['E', 0.34, 0.07, 0.24, 0.1], ['E', 0, 0.98, 0.46, 0.26], ['E', 0, 1.42, 0.62, 0.6],
    ['E', -0.66, 1.78, 0.32, 0.25], ['E', 0.66, 1.78, 0.32, 0.25], ['T', [[-0.8, 1.9], [-0.94, 2.22], [-0.62, 1.98]]], ['T', [[0.8, 1.9], [0.94, 2.22], [0.62, 1.98]]], ['E', 0, 2.12, 0.36, 0.34], ['E', 0, 1.94, 0.3, 0.2],
    ['T', [[-0.3, 2.18], [-1.05, 2.46], [-0.33, 2.0]]], ['T', [[0.3, 2.18], [1.05, 2.46], [0.33, 2.0]]], ['T', [[-0.12, 2.4], [-0.02, 2.86], [0.06, 2.42]]], ['T', [[0.02, 2.42], [0.2, 2.78], [0.18, 2.36]]],
    ['T', [[-0.16, 1.86], [-0.2, 2.06], [-0.08, 1.9]]], ['T', [[0.16, 1.86], [0.2, 2.06], [0.08, 1.9]]],
    ['C', -0.66, 1.66, -0.9, 1.06, 0.28], ['E', -0.92, 0.96, 0.17, 0.16], ['C', 0.66, 1.66, 1.0, 2.14, 0.27], ['C', 1.0, 2.14, 1.08, 2.58, 0.23], ['E', 1.08, 2.62, 0.15, 0.14],
    ['C', 1.1, 2.62, 1.34, 3.2, 0.1], ['T', [[1.16, 2.86], [1.3, 3.58], [1.66, 3.5], [1.4, 2.82]]]] },
  { name: 'GOBLIN SHAMAN', h: 2.9, rgb: ['150,90,255', '110,255,190'], eye: [[-0.02, 1.56], [0.18, 1.56]], P: [['T', [[-0.56, 0.02], [-0.36, 1.2], [0.02, 1.42], [0.38, 1.2], [0.56, 0.02]]], ['E', 0.06, 1.55, 0.3, 0.28],
    ['T', [[-0.2, 1.62], [-0.88, 1.86], [-0.22, 1.46]]], ['T', [[0.3, 1.62], [0.96, 1.86], [0.32, 1.46]]], ['T', [[-0.12, 1.78], [-0.34, 2.34], [0.0, 1.86]]], ['T', [[0.04, 1.82], [0.06, 2.46], [0.16, 1.82]]], ['T', [[0.2, 1.78], [0.46, 2.32], [0.12, 1.86]]],
    ['C', 0.26, 1.18, 0.66, 1.42, 0.17], ['C', 0.66, 0.0, 0.74, 2.5, 0.07], ['E', 0.75, 2.6, 0.15, 0.14], ['T', [[0.66, 2.66], [0.5, 2.9], [0.68, 2.74]]], ['T', [[0.84, 2.66], [1.0, 2.9], [0.82, 2.74]]],
    ['C', -0.3, 1.16, -0.7, 1.34, 0.15], ['E', -0.78, 1.37, 0.1, 0.09], ['E', -0.98, 1.62, 0.08, 0.08], ['E', -1.14, 1.88, 0.06, 0.06], ['E', -1.24, 2.1, 0.045, 0.045]] }];
let DGPC = null;
function dgPickOne(F, base, hpx, a, t, sel) {
  const W = 420, Hh = 560; if (!DGPC) { DGPC = [0, 1].map(() => { const c = document.createElement('canvas'); c.width = W * 2; c.height = Hh * 2; return c; }); }
  const c2 = DGPC[0].getContext('2d'), c3 = DGPC[1].getContext('2d'), sc = hpx / F.h * (1 + 0.012 * Math.sin(t * 2.3));
  c2.setTransform(2, 0, 0, 2, 0, 0); c2.globalCompositeOperation = 'source-over'; c2.clearRect(0, 0, W, Hh); c2.save(); c2.translate(W / 2, Hh - 20); c2.scale(sc, -sc); c2.fillStyle = c2.strokeStyle = '#fff'; c2.lineCap = 'round'; c2.lineJoin = 'round';
  for (const p of F.P) { c2.beginPath(); if (p[0] === 'E') { c2.ellipse(p[1], p[2], p[3], p[4], p[5] || 0, 0, 2 * PI); c2.fill(); } else if (p[0] === 'C') { c2.moveTo(p[1], p[2]); c2.lineTo(p[3], p[4]); c2.lineWidth = p[5]; c2.stroke(); } else { p[1].forEach((q, k) => k ? c2.lineTo(q[0], q[1]) : c2.moveTo(q[0], q[1])); c2.closePath(); c2.fill(); c2.lineWidth = 0.05; c2.stroke(); } }
  c2.restore();
  c3.setTransform(1, 0, 0, 1, 0, 0); c3.globalCompositeOperation = 'source-over'; c3.clearRect(0, 0, W * 2, Hh * 2); for (const [ox, oy] of [[-5, 0], [5, 0], [0, -5], [0, 5], [-4, -4], [4, -4], [-4, 4], [4, 4]]) c3.drawImage(DGPC[0], ox, oy);
  c3.globalCompositeOperation = 'destination-out'; c3.drawImage(DGPC[0], 0, 0); c3.globalCompositeOperation = 'source-in'; c3.fillStyle = `rgb(${F.rgb[1]})`; c3.fillRect(0, 0, W * 2, Hh * 2);
  c2.globalCompositeOperation = 'source-in'; const top = hpx, gr = c2.createLinearGradient(0, Hh - 20, 0, Hh - 20 - top); gr.addColorStop(0, `rgba(${F.rgb[0]},0.1)`); gr.addColorStop(0.35, `rgba(${F.rgb[0]},0.9)`); gr.addColorStop(1, `rgba(${F.rgb[1]},1)`); c2.fillStyle = gr; c2.fillRect(0, 0, W, Hh);
  c2.globalCompositeOperation = 'source-atop'; c2.fillStyle = 'rgba(20,8,30,0.28)'; for (let y = (t * 40) % 7; y < Hh; y += 7) c2.fillRect(0, y, W, 2.2);
  c2.globalCompositeOperation = 'destination-out'; c2.translate(W / 2, Hh - 20); c2.scale(sc, -sc); c2.fillStyle = 'rgba(0,0,0,0.85)'; for (const [ex, ez] of F.eye) { c2.beginPath(); c2.ellipse(ex, ez, 0.08, 0.055, 0, 0, 2 * PI); c2.fill(); } c2.setTransform(2, 0, 0, 2, 0, 0); c2.globalCompositeOperation = 'source-over';
  const x0 = base[0] - W / 2, y0 = base[1] - (Hh - 20), fl = 0.9 + 0.1 * Math.sin(t * 19) * Math.sin(t * 7), dim = sel === 0 ? 1 : sel > 0 ? 1 : 0.35;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = 0.55 * a * fl * dim; ctx.filter = 'blur(14px)'; ctx.drawImage(DGPC[0], x0, y0, W, Hh); ctx.filter = 'none'; ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 0.9 * a * fl * dim; ctx.drawImage(DGPC[0], x0, y0, W, Hh);
  ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = 0.9 * a * dim; ctx.drawImage(DGPC[1], x0, y0, W, Hh); ctx.restore();
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (const [ex, ez] of F.eye) { const q = [base[0] + ex * sc, base[1] - ez * sc], r = Math.max(2.2, 0.06 * sc); ctx.beginPath(); ctx.ellipse(q[0], q[1], r * 1.4, r, 0, 0, 2 * PI); ctx.fillStyle = `rgba(255,250,210,${a})`; ctx.fill(); glow16(q, r * 6, F.rgb[1], 0.8 * a); } ctx.restore();
}
function dgPick(t) {
  const a = clamp(sv('pkA', 0)); if (a <= 0.01) return; const hpx = sv('pkS', 330), y = sv('pkY', vh * 0.62), sel = sv('pkSel', 0), gap = sv('pkGap', 0.26);
  { const g = ctx.createRadialGradient(vw / 2, y - hpx * 0.4, 30, vw / 2, y - hpx * 0.4, vh * 0.7); g.addColorStop(0, `rgba(8,4,24,${0.25 * a})`); g.addColorStop(1, `rgba(8,4,24,${0.75 * a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, vw, vh); }
  const r0 = eOutBack(clamp(a * 1.4), 1.3), r1 = eOutBack(clamp(a * 1.4 - 0.25), 1.3);
  if (r0 > 0.01) dgPickOne(DGPICK[0], [vw * (0.5 - gap), y], hpx * r0 * (sel < 0 ? 1.08 : 1), clamp(a * 2), t, sel < 0 ? 1 : sel > 0 ? -1 : 0);
  if (r1 > 0.01) dgPickOne(DGPICK[1], [vw * (0.5 + gap), y], hpx * r1 * 0.9 * (sel > 0 ? 1.08 : 1), clamp(a * 2 - 0.3), t, sel > 0 ? 1 : sel < 0 ? -1 : 0);
}
// ---------------------------------------------------------------- the bolt of the battle mage, the slashes of the swords
function dgBoltPath(A, B, t, sd, jt) { const P = [A]; for (let j = 1; j < 9; j++) { const u = j / 9; P.push([lerp(A[0], B[0], u) + (hash(j + Math.floor(t * 30), sd) - 0.5) * jt, lerp(A[1], B[1], u) + (hash(j + Math.floor(t * 30), sd + 1) - 0.5) * jt]); } P.push(B); return P; }
function dgBoltDraw(P, w, a) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; for (const [ww, al, col] of [[w * 3.2, 0.3, '120,200,255'], [w * 1.4, 0.6, '170,235,255'], [w * 0.5, 1, '245,252,255']]) { ctx.beginPath(); P.forEach((q, i) => i ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1])); ctx.strokeStyle = `rgba(${col},${al * a})`; ctx.lineWidth = Math.max(0.8, ww); ctx.stroke(); } ctx.restore(); }
function dgSlash(P, u, kind, f, clip) {
  const q = ip(P[0], P[1], P[2]), s = IS, pz = kind === 1, col = pz ? '120,255,140' : '180,120,255', e = eo3(clamp(u / 0.5)), fade = 1 - clamp((u - 0.5) / 0.5); if (fade <= 0.01) return;
  dgEmitC(clip, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.translate(q[0], q[1]); ctx.scale(f, 1); ctx.lineCap = 'round';
    for (const [rr, w, al] of [[1.0, 0.22, 0.35], [1.0, 0.09, 0.9]]) { ctx.beginPath(); ctx.arc(0, -s * 0.2, s * rr, -2.4, -2.4 + 2.6 * e); ctx.strokeStyle = `rgba(${col},${al * fade})`; ctx.lineWidth = s * w; ctx.stroke(); }
    for (let i = 0; i < 8; i++) { const an = -2.4 + 2.6 * hash(i, 8101), d = s * (0.8 + 0.6 * u), x = Math.cos(an) * d, y = -s * 0.2 + Math.sin(an) * d; ctx.beginPath(); ctx.arc(x, y, s * 0.05 * (1 - u), 0, 7); ctx.fillStyle = `rgba(${col},${fade})`; ctx.fill(); }
    ctx.restore(); });
}
// ---------------------------------------------------------------- who is in the armory, the labyrinth, the tunnel: the Minotaur, the heroes of night 7, the bolts
function dgActorsL(zone, t, clipS, lclip) {
  const out = [], inZ = P => dgZoneOf(P) === zone && (zone !== 'tun' || dgSpVis(P) > 0.3);
  if ((ST.mnP != null || ST.mnPath != null) && sv('mnA', 1) > 0.01) { const q = ST.mnPath ? dgPolyAt(ST.mnPath, sv('mnU', 0), DGL.zf) : { P: ST.mnP, f: 1 }, P = q.P; if (inZ(P)) {
    const f = ST.mnf != null ? sv('mnf', 1) : q.f; out.push({ k: P[0] + P[1] + 0.3, fn: () => dgMinotaur(P, { t, f, k: sv('mnK', 1), a: sv('mnA', 1), rise: sv('mnRise', 1), walk: sv('mnWalk', 0), run: sv('mnRun', 0), roar: sv('mnRoar', 0), swing: sv('mnSwing', 0), ph: ST.mnPh != null ? sv('mnPh', 0) : sv('mnU', t) * 2.6, eye: sv('mnEye', 1), steam: sv('mnSteam', 1), sniff: sv('mnSniff', 0), clip: clipS, lclip }) }); } }
  if ((ST.bmU != null || ST.bmP != null) && sv('bmA', 1) > 0.01) { const q = ST.bmU != null ? dgPathAt(sv('bmU', 0)) : { P: ST.bmP, f: 1 }, P = q.P; if (inZ(P)) { const vis = zone === 'tun' ? dgSpVis(P) : 1, dn = clamp(sv('bmDown', 0)), hu = clamp(sv('bmHurt', 0));
    out.push({ k: P[0] + P[1], fn: () => { const p = ip(P[0], P[1], P[2]); ctx.save(); if (dn > 0.01) { ctx.translate(p[0], p[1]); ctx.rotate(-1.35 * eo3(dn) * (ST.bmf != null ? sv('bmf', 1) : q.f)); ctx.translate(-p[0], -p[1]); }
      const r = dgHero('mage', P, { t, f: ST.bmf != null ? sv('bmf', 1) : q.f, run: sv('bmRun', 0), ph: sv('bmU', t * 2) * 4.6, a: sv('bmA', 1) * vis * (1 - 0.8 * clamp((dn - 0.6) / 0.4)), fear: sv('bmFear', 0), atk: sv('bmAtk', 0), pal: 1, clip: clipS, lclip }); ctx.restore();
      if (hu > 0.01) dgEmitC(clipS, () => { const c = ip(P[0], P[1], P[2] + 1.0); glow16(c, IS * 1.4, hu > 0.5 ? '170,110,255' : '110,255,130', 0.6 * Math.sin(hu * PI)); });
      if (r && r.tip) ST.__bmTip = r.tip; } }); } }
  if ((ST.bkU != null || ST.bkPath != null) && sv('bkA', 1) > 0.01) { const q = ST.bkPath ? dgPolyAt(ST.bkPath, sv('bkPU', 0), DGL.zf) : dgPathAt(sv('bkU', 0)), dr = ST.bkPath ? 0 : sv('bkDr', 0), H = DGK.sp;
    if (dr) { const ax = q.P[0] + H.a, ay = q.P[1] + H.a, r = Math.hypot(ax, ay) || 1; q.P = [-H.a + ax * (r + dr) / r, -H.a + ay * (r + dr) / r, q.P[2]]; } const P = q.P; if (inZ(P)) { const vis = zone === 'tun' ? dgSpVis(P) : 1, f = ST.bkf != null ? sv('bkf', 1) : (sv('bkdir', 1) > 0 ? q.f : -q.f);
    out.push({ k: P[0] + P[1] + 0.25, fn: () => { dgHero('knight', P, { t, f, run: sv('bkRun', 0), ph: (ST.bkPath ? sv('bkPU', 0) : sv('bkU', 0)) * 4.4, a: sv('bkA', 1) * vis, fear: sv('bkFear', 0), atk: sv('bkAtk', 0), torch: sv('bkTorch', 0), torchDrop: sv('bkTorchDrop', 0), pal: 0, clip: clipS, lclip }); } }); } }
  if (sv('mgBolt', 0) > 0.001 && ST.mgT) { const T = ST.mgT; if (dgZoneOf(T) === zone) { const u = clamp(sv('mgBolt', 0)), ric = clamp(sv('mgRic', 0));
    out.push({ k: 99, fn: () => dgEmitC(lclip, () => { const S = ST.mgS ? ip(ST.mgS[0], ST.mgS[1], ST.mgS[2]) : (ST.__bmTip || ip(T[0] + 3, T[1], T[2] + 1)), B = ip(T[0], T[1], T[2]), e = eo3(u), E2 = [lerp(S[0], B[0], e), lerp(S[1], B[1], e)], al = u < 1 ? 1 : 0;
      if (u > 0.01 && ric < 0.6) dgBoltDraw(dgBoltPath(S, E2, t, 8201, IS * 0.5), IS * 0.09, (1 - ric * 1.6) || 1);
      if (u > 0.95) { glow16(B, IS * (1.6 + 1.0 * ric), '170,235,255', 0.9 * (1 - ric * 0.7)); }
      if (ric > 0.01 && ST.mgR) { const R = ip(ST.mgR[0], ST.mgR[1], ST.mgR[2]), e2 = eo3(clamp(ric / 0.5)), E3 = [lerp(B[0], R[0], e2), lerp(B[1], R[1], e2)]; dgBoltDraw(dgBoltPath(B, E3, t, 8211, IS * 0.45), IS * 0.08, 1 - clamp((ric - 0.7) / 0.3)); if (ric > 0.45) glow16(R, IS * 2.2, '190,240,255', 0.9 * (1 - clamp((ric - 0.5) / 0.5))); }
      void al; }) });
    dgLight(ip(T[0], T[1], T[2]), IS * 7, [160, 225, 255], 0.9 * Math.sin(clamp(u) * PI / 2) * (1 - 0.6 * ric), lclip); } }
  if (zone === 'tun' && sv('tnWall', 0) > 0.01) { const u = sv('tnWU', 142.6), P = dgPathAt(u).P; out.push({ k: P[0] + P[1] + 0.5, fn: () => dgTunWall(u, sv('tnWall', 0), t) }); }
  const au = clamp(sv('zAura', 0)); if (au > 0.01 && (ST.zx != null || ST.zu != null)) { const P = ST.zu != null ? dgPathAt(sv('zu', 0)).P : [ST.zx, sv('zy', -0.9), sv('zz', 0)]; if (dgZoneOf(P) === zone) {           // Zero's bar is full: a golden aura
    const b = ip(P[0], P[1], P[2]), top = ip(P[0], P[1], P[2] + 2.6), s = IS; dgLight(ip(P[0], P[1], P[2] + 0.8), IS * (4 + 3 * au), [255, 214, 110], 0.9 * au, lclip);
    out.push({ k: P[0] + P[1] - 0.2, fn: () => dgEmitC(clipS, () => { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const pl = 0.85 + 0.15 * Math.sin(t * 6);
      const g = ctx.createLinearGradient(0, b[1], 0, top[1] - s * 1.2); g.addColorStop(0, `rgba(255,220,120,${0.5 * au * pl})`); g.addColorStop(1, 'rgba(255,220,120,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(b[0] - s * 0.55, b[1]); ctx.lineTo(b[0] - s * 0.3, top[1] - s * 1.2); ctx.lineTo(b[0] + s * 0.3, top[1] - s * 1.2); ctx.lineTo(b[0] + s * 0.55, b[1]); ctx.closePath(); ctx.fill();
      for (let r = 0; r < 2; r++) { const u = (t * 0.9 + r * 0.5) % 1; ctx.beginPath(); ctx.ellipse(b[0], b[1], s * (0.4 + 0.9 * u), s * (0.2 + 0.45 * u), 0, 0, 2 * PI); ctx.strokeStyle = `rgba(255,226,140,${0.8 * (1 - u) * au})`; ctx.lineWidth = Math.max(1, s * 0.05); ctx.stroke(); }
      for (let i = 0; i < 14; i++) { const u = (t * 0.7 + hash(i, 8401)) % 1, x = b[0] + (hash(i, 8402) - 0.5) * s * 1.2, y = b[1] - u * s * 2.6; ctx.beginPath(); ctx.arc(x, y, Math.max(0.8, s * 0.04 * (1 - u)), 0, 7); ctx.fillStyle = `rgba(255,240,170,${au * Math.sin(u * PI)})`; ctx.fill(); }
      glow16(ip(P[0], P[1], P[2] + 0.7), s * 1.6, '255,214,110', 0.45 * au * pl); ctx.restore(); }) }); } }
  if (ST.tdP && sv('tdA', 1) > 0.01 && dgZoneOf(ST.tdP) === zone) { const P = ST.tdP, kk = clamp(sv('tdK', 1)); out.push({ k: P[0] + P[1] + 0.1, fn: () => { const a = ip(P[0], P[1], P[2] + 0.04), b = ip(P[0] + 0.45, P[1] - 0.12, P[2] + 0.06); line([a, b], DGINK, Math.max(1.2, IS * 0.085)); line([a, b], '#6a4a30', Math.max(0.7, IS * 0.05));        // a torch on the floor
    if (kk > 0.02) { dgFlame([b[0], b[1]], IS * 0.34 * kk, t, 93, kk, clipS); dgLight([b[0], b[1] - IS * 0.2], IS * 5.5 * (0.4 + 0.6 * kk), [255, 170, 92], 0.85 * kk, lclip); } } }); }
  for (const s of ['1', '2']) { const u = sv('sl' + s, 0), P = ST['sl' + s + 'P']; if (u > 0.001 && u < 1 && P && dgZoneOf(P) === zone) out.push({ k: 98, fn: () => dgSlash(P, u, sv('sl' + s + 'K', 1), sv('sl' + s + 'f', 1), clipS) }); }
  return out;
}
